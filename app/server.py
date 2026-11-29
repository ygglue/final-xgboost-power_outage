"""
app/server.py
Local web demo for the outage probability model. No framework: Python standard library
server plus one HTML page.

Run from the project folder:
    python app/server.py            then open http://localhost:8000
    python app/server.py --port 8080

What it does
- Loads the saved model once, scores every recloser-day in the modeling dataset at start-up.
- For a chosen date, returns each recloser's calibrated probability, risk level, the
  known outcome, and the three inputs that pushed the probability most (TreeSHAP).
- If app/data/barangays.geojson and app/data/recloser_barangays.csv exist, the page
  also draws a barangay map coloured by the probability of the serving recloser.

Dates before 2026 were used for training; 2026 dates are the held-out test period.
"""

import argparse
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np
import pandas as pd
import xgboost as xgb

APP = Path(__file__).resolve().parent
ROOT = APP.parent
sys.path.insert(0, str(ROOT))
from predict import LOW_CUTOFF, load, make_X, predict, risk_level  # noqa: E402

DATA = ROOT / "data" / "recloser_modeling_dataset_66f.csv"
GEOJSON = APP / "data" / "barangays.geojson"
COVERAGE = APP / "data" / "recloser_barangays.csv"
TEST_START = "2026-01-01"

print("Loading model and scoring the dataset...")
CARD, MODELS = load()
TH = CARD["alert_threshold"]
DF = pd.read_csv(DATA)
DF["prob"] = predict(DF, CARD, MODELS)
DF["risk"] = risk_level(DF["prob"].to_numpy(), TH)
FEATURE_NAMES = [f for f in CARD["features"] if f != "recloser"] + [
    "rc_" + r.replace(" ", "_") for r in CARD["reclosers"]
]
DATES = sorted(DF["date"].unique())
print(f"Ready: {len(DF):,} recloser-days, {len(DATES):,} dates, threshold {TH:.3f}")

LABELS = {
    "forecast_precipitation_mm": "Forecast rainfall (mm)",
    "forecast_precipitation_vs_fit_p90": "Rainfall vs usual high (p90 ratio)",
    "forecast_gust_vs_fit_p90": "Gust vs usual high (p90 ratio)",
    "forecast_wind_speed_mean_kmh": "Mean wind speed (km/h)",
    "forecast_wind_gust_max_kmh": "Max wind gust (km/h)",
    "forecast_humidity_max_pct": "Max humidity (%)",
    "forecast_humidity_min_pct": "Min humidity (%)",
    "forecast_apparent_temperature_max_c": "Max apparent temperature (C)",
    "forecast_wind_gust_max_lag1d_kmh": "Previous-day max gust (km/h)",
    "forecast_temperature_mean_prev3d_c": "Mean temperature, last 3 days (C)",
    "outage_days_prev90d": "Outage days, last 90 days",
    "outage_days_prev30d": "Outage days, last 30 days",
    "forecast_temperature_min_c": "Min temperature (C)",
    "forecast_temperature_max_c": "Max temperature (C)",
    "forecast_humidity_mean_pct": "Mean humidity (%)",
}


def label(name):
    if name in LABELS:
        return LABELS[name]
    if name.startswith("rc_"):
        return "Recloser: " + name[3:].replace("_", " ")
    return name.replace("forecast_", "").replace("_", " ")


def reasons(rows):
    """Top three TreeSHAP contributions per row, averaged over the seed models."""
    X = make_X(rows, CARD)
    contrib = np.mean(
        [m.get_booster().predict(xgb.DMatrix(X), pred_contribs=True) for m in MODELS], axis=0
    )[:, :-1]
    out = []
    for i in range(len(rows)):
        top = np.argsort(-np.abs(contrib[i]))[:3]
        out.append([
            {
                "feature": label(FEATURE_NAMES[j]),
                "value": round(float(X[i, j]), 2),
                "effect": "raises" if contrib[i, j] > 0 else "lowers",
            }
            for j in top
        ])
    return out


def day(date):
    rows = DF[DF["date"] == date].sort_values("prob", ascending=False).reset_index(drop=True)
    why = reasons(rows)
    return {
        "date": date,
        "period": "held-out test (2026)" if date >= TEST_START else "training period",
        "threshold": TH,
        "low_cutoff": LOW_CUTOFF,
        "reclosers": [
            {
                "recloser": r.recloser,
                "probability": round(float(r.prob), 4),
                "risk": r.risk,
                "outcome": int(r.outage_label),
                "reasons": why[i],
            }
            for i, r in rows.iterrows()
        ],
    }


def map_layer():
    if not GEOJSON.exists():
        return {"available": False}
    coverage = []
    if COVERAGE.exists():
        cov = pd.read_csv(COVERAGE, dtype=str).dropna(subset=["recloser", "barangay"])
        cov = cov[(cov["recloser"].str.strip() != "") & (cov["barangay"].str.strip() != "")]
        coverage = cov[["recloser", "barangay"]].to_dict(orient="records")
    return {
        "available": True,
        "geojson": json.loads(GEOJSON.read_text(encoding="utf-8")),
        "coverage": coverage,
    }


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, obj, code=200):
        self.send(code, json.dumps(obj).encode("utf-8"), "application/json")

    def do_GET(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        if url.path in ("/", "/index.html"):
            return self.send(200, (APP / "index.html").read_bytes(), "text/html; charset=utf-8")
        if url.path == "/api/dates":
            return self.send_json({"dates": DATES, "test_start": TEST_START})
        if url.path == "/api/day":
            date = q.get("date", [""])[0]
            if date not in set(DATES):
                return self.send_json({"error": f"No data for {date}"}, 404)
            return self.send_json(day(date))
        if url.path == "/api/map":
            return self.send_json(map_layer())
        self.send_json({"error": "not found"}, 404)

    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    port = ap.parse_args().port
    print(f"Open http://localhost:{port}  (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
