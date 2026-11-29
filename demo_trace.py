"""
demo_trace.py
Demonstration for the prediction model: trace recloser-days from the 2026 test set.

Every case below was held out of training (the final model was trained on records
before 2026). For each case the script prints:
  - the calibrated outage probability and the known outcome,
  - the inputs that pushed the probability up or down (TreeSHAP from XGBoost),
  - a check that the explanation adds up to the model's own prediction.
It ends by relating the cases to the overall test performance.

Run from the project folder:
    python demo_trace.py
    python demo_trace.py --date 2026-08-11 --recloser MENDOZA     # trace one specific day
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.metrics import average_precision_score, roc_auc_score

from predict import load, make_X, predict

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "recloser_modeling_dataset_66f.csv"
TEST_START = "2026-01-01"
TOP_N = 6


def explain(te, X, models, card):
    """Average TreeSHAP contributions (log-odds scale) over the seed models."""
    names = [f for f in card["features"] if f != "recloser"] + [
        "rc_" + r.replace(" ", "_") for r in card["reclosers"]
    ]
    contrib = np.mean(
        [m.get_booster().predict(xgb.DMatrix(X), pred_contribs=True) for m in models], axis=0
    )
    return names, contrib


def trace(i, label, te, X, names, contrib, th):
    r = te.loc[i]
    c = contrib[i, :-1]
    base = contrib[i, -1]
    raw_logit = base + c.sum()
    raw_prob = 1 / (1 + np.exp(-raw_logit))
    print(f"\n=== {label} ===")
    print(f"{r.date.date()}  {r.recloser}")
    print(f"Calibrated outage probability: {r.prob:.1%}   (alert threshold {th:.3f} -> "
          f"{'ALERT' if r.prob >= th else 'no alert'})")
    print(f"Actual outcome:                {'OUTAGE' if r.outage_label == 1 else 'no outage'}")
    print(f"Average outage chance (start): {1 / (1 + np.exp(-base)):.1%}")
    for j in np.argsort(-np.abs(c))[:TOP_N]:
        arrow = "raises" if c[j] > 0 else "lowers"
        print(f"  {names[j]:40s} value = {X[i, j]:8.2f}   {arrow} risk ({c[j]:+.2f})")
    print(f"All contributions add up to a raw probability of {raw_prob:.1%}; "
          f"Platt calibration turns this into {r.prob:.1%}.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--recloser")
    args = ap.parse_args()

    card, models = load()
    th = card["alert_threshold"]
    df = pd.read_csv(DATA, parse_dates=["date"])
    te = df[df.date >= TEST_START].reset_index(drop=True)
    te["prob"] = predict(te, card, models)
    X = make_X(te, card)
    names, contrib = explain(te, X, models, card)

    # Check 1: the explanation reproduces the model's own prediction.
    raw = np.mean([m.predict_proba(X)[:, 1] for m in models], axis=0)
    raw = np.clip(raw, 1e-6, 1 - 1e-6)
    shap_raw = 1 / (1 + np.exp(-contrib.sum(axis=1)))
    # The average of per-seed log-odds differs slightly from the log-odds of the average
    # probability, so compare with a small tolerance.
    print(f"Check: SHAP explanation vs model raw probability, max difference = "
          f"{np.abs(shap_raw - raw).max():.3f}")
    # Check 2: probabilities match the saved results file.
    saved = pd.read_csv(HERE / "reports" / "test_predictions.csv")
    print(f"Check: max difference from reports/test_predictions.csv = "
          f"{np.abs(saved.prob_XGBoost.to_numpy() - te.prob.to_numpy()).max():.6f}")

    if args.date:
        sel = te[(te.date == args.date) & (te.recloser.str.upper() == (args.recloser or "").upper())]
        if sel.empty:
            raise SystemExit("No test row for that date and recloser.")
        trace(sel.index[0], "Requested case", te, X, names, contrib, th)
        return

    pos = te[te.outage_label == 1].sort_values("prob", ascending=False)
    neg = te[te.outage_label == 0].sort_values("prob", ascending=False)
    quiet = neg[(neg.prob > 0.003) & (neg.prob < 0.012)]
    trace(pos.index[0], "HIT: highest-probability outage day", te, X, names, contrib, th)
    trace(neg.index[0], "BOUNDARY CASE: high probability but no outage", te, X, names, contrib, th)
    trace(pos.index[-1], "MISS: outage the model gave almost no chance", te, X, names, contrib, th)
    trace(quiet.index[0], "QUIET DAY: low probability, no outage", te, X, names, contrib, th)

    y, p = te.outage_label.to_numpy(), te.prob.to_numpy()
    top = np.argsort(-p)[: int(round(0.05 * len(p)))]
    hi = p >= 0.5
    print("\n=== Overall test performance (2026, held out) ===")
    print(f"Recloser-days: {len(te)}   outages: {int(y.sum())} ({y.mean():.2%})")
    print(f"ROC-AUC: {roc_auc_score(y, p):.3f}   average precision: "
          f"{average_precision_score(y, p):.3f} ({average_precision_score(y, p) / y.mean():.1f}x random)")
    print(f"Mean predicted probability {p.mean():.2%} vs observed outage rate {y.mean():.2%}")
    print(f"Highest-risk 5% of days ({len(top)}): {int(y[top].sum())} of {int(y.sum())} outages")
    print(f"Days predicted at 50% or more: {int(hi.sum())}, of which {int(y[hi].sum())} had outages "
          f"({y[hi].mean():.0%}), so a high probability is a risk level, not a guarantee")


if __name__ == "__main__":
    main()
