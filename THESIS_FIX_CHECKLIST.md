# Thesis Fix Checklist

Tick an item by changing `[ ]` to `[x]`. IDs match `THESIS_REVIEW_NOTES.md`, which has the details and
suggested wording. Pages are the printed page numbers in "POWER OUTAGE THESIS - II (5).pdf".

**Progress:** 105 / 119 done (checked against the Google Doc on 2026-11-13; C5 skipped by choice)

---

## A. Major issues

- [x] **A1** p. 41: Replace the broken Step 4 opening paragraph ("Of the records, records, or about ,") with the time-split paragraph
- [x] **A2a** p. 38: Step 3 says weather was "matched by date"; change to date + recloser location
- [x] **A2b** p. 36: Section 4.6 says "Puerto Princesa City location"; change to each recloser's barangay location
- [ ] **A2c** Step 3 code: merge weather on date + location, and compute lags per location
- [ ] **A2d** Confirm which location key the weather download script used
- [x] **A3a** p. 26: Rewrite Section 3.3: weighting was tested, and the final model uses no weighting
- [x] **A3b** p. 81: Recommendation 10: mention the weighting options tested
- [x] **A4a** p. 51: Brier benchmark: replace "< 0.25" with "beats the base-rate baseline (BSS > 0)"
- [x] **A4b** p. 51: Fix the justification sentence (uninformative Brier = p(1 − p))
- [x] **A4c** p. 59: Table 5.5: update the Brier benchmark column
- [x] **A4d** Abstract and Chapter 6, conclusion 2: update the Brier benchmark wording
- [x] **A5a** pp. 41–48: Renumber Step 4 sub-steps 4.1–4.9 so they don't clash with the section numbers
- [x] **A5b** pp. 41–48: Update in-text references "(4.6)", "(4.7)", "(4.8)"
- [x] **A6a** p. 31: Table 4.2: replace the p90 values (15.96 mm / 30.2 km/h) with the per-recloser ranges (16.4–21.8 mm / 41.7–43.3 km/h)
- [x] **A6b**
- [x] **A7** p. 53 and Gantt chart: Rename the "Prototype Development" phase
- [x] **A8a** p. 61: Fix "Of the received no warning (99.56%)" → 2,385 of 2,442 (97.7%)
- [x] **A8b** p. 76: Discussion, first bullet: move "outage rate." back after "2.40%"
- [x] **A8c** p. 75: Fix the "which neither changes ... performance.." sentence
- [x] **A9a** References: add Pedregosa et al. (2011)
- [x] **A9b** References: add Hunter (2007)
- [x] **A9c** References: add Lundberg et al. (2020)
- [x] **A9d** References: add Open-Meteo (2026)
- [x] **A9e** References: add Fu et al. (2022) *(placeholder removed and Dong et al. 2025 added; change in-text "(Fu et al., 2022)" to "(Dong et al., 2025)")*
- [x] **A9f** Sivhugwana & Rangana (2025): not adding the reference, so delete its in-text sentence in Table 4.1 text ("In a study by Sivhugwana and Rangana (2025)...")
- [x] **A9g** References: add Ke et al. (2017), if LightGBM is listed in 4.6
- [x] **A9h** References: delete Google Research (2024), Colab
- [x] **A9i** References: delete Waskom (2021), Seaborn
- [x] **A9j** References: delete the empty PAGASA (2026) entry
- [x] **A9k** References: delete Pressman & Maxim (2020), or cite it
- [x] **A9l** References: Python Software Foundation 2023 / v3.11 → 2024 / 3.13
- [x] **A9m** References: complete the Philippine Information Agency (2026) entry
- [x] **A10** p. 49: Step 5: remove "Seaborn"

## B. Tables, figures and numbering

- [x] **B1** p. 43: Replace the "Table n.n Name" caption on the rolling-folds table → "Table 4.7 Rolling Validation Folds"; then hyperparameter table 4.7 → 4.8 and "ranges in Table 4.7" → "4.8"
- [x] **B2** p. 50: Renumber the Evaluation Metrics table (it is labeled 4.5, which is already used)
- [x] **B3** p. 32: Rename Table 4.3 to "Lagged and Cumulative Weather Features"
- [x] **B4** p. 33: Table 4.5: add a description for `network_outage_unit_days_prev7d`
- [x] **B5** pp. 30–34: Add a table for `forecast_gust_x_veg5m`, `forecast_precipitation_x_veg5m` and `recloser`
- [x] **B6** p. 31: `forecast_weather_code`: "(categorical)" → "numeric WMO weather code"
- [x] **B7** p. 30: Table 4.1: day-of-year angle 2π(day − 1)/365 → 2π(day − 1)/N (N = 365 or 366)
- [x] **B8** pp. 60–69: Renumber the figures (5.3 is missing; "Figure 5.B1")
- [x] **B9** p. 61: (Optional) Renumber the baseline tables 5.6a–d so they don't share "5.6" with the confusion matrix *(resolved: the confusion-matrix Table 5.6 was removed from Chapter 5)*
- [ ] **B10** pp. 63–65: Widen Tables 5.6b and 5.6c (landscape or smaller font) so words don't wrap
- [x] **B11** p. 70: Table 5.8, rank 6: direction wording for `forecast_humidity_max_pct`
- [ ] **B12** pp. ii–iii: Regenerate the table of contents and the lists of figures and tables (Chapters V–VI, new tables and figures, page numbers, titles)

## C. Content consistency

- [x] **C1** pp. 4, 31, 35: Study period: "September 2022 to (September) 2026" → "August 2022 to October 2026"
- [x] **C2** p. 88: Appendix B: purchased data years (2021–2025) vs study period
- [x] **C3** p. 37: Step 2: restore the sentence on why 21 reclosers were reduced to 9
- [x] **C4** p. 17: Table 2.3, Liaqat row: remove "hour" from the temporal features
- [ ] **C5** p. 8: Definition of Warning Threshold: add the 52–68% recall band *(skipped by choice; Step 4(h) already states the band)*
- [x] **C6** p. 8: Definition of Temporal Lag Features: add lagged weather
- [x] **C7** p. 4: Objective 4: "overall accuracy" → "overall predictive performance"
- [x] **C8** pp. 50–51: Use one wording for the priority/primary metric (recall vs F1 vs Brier)
- [x] **C9** p. 51: Check that the cited papers support AUC ≥ 0.75 and F1 ≥ 0.60
- [x] **C10** p. 52: Baseline paragraph: add "standardized inputs" for Logistic Regression
- [x] **C11** p. 36: Section 4.6: add LightGBM to the libraries
- [x] **C12** p. 81: Recommendation 11: "by barangay" → "by recloser"
- [x] **C13** p. 28: Section 4.2: add the missing period after "one day ahead"
- [x] **C14** pp. 25, 35 *(partly done: "SHAP will help determine" still future tense)*: Change future tense to past tense ("will be used", "to be used")

## D. Front matter and names

- [x] **D1** Use the same name spelling everywhere: "Kert Ace" vs "Kert-Ace"
- [x] **D2** Title page: "Department OF" → "Department of"
- [x] **D3** Fill in the AI-use certification table
- [x] **D4** Fill in the Ethics, Privacy and Data Compliance statement
- [ ] **D5** Fill in the acknowledgments and approval sheet names *(acknowledgments done; approval-sheet names still [Name, Degree])*
- [x] **D6** Appendix D: fix its title (it duplicates Appendix C)

## E. Typos and formulas

- [x] **E1** p. 1: "th e loss" → "the loss"
- [x] **E2** p. 1: "Franciso" → "Francisco"
- [x] **E3** p. 1: "resulting to" → "resulting in"
- [x] **E4** p. 2: "outages does ... may be influence" → "do ... influenced"
- [x] **E5** p. 3: "a XGBoost-based" → "an XGBoost-based"
- [x] **E6** p. 3: "Brier Score ?" → "Brier score?"
- [x] **E7** p. 5: "informations" → "information"
- [x] **E8** p. 9: "Logistics Regression" → "Logistic Regression"
- [x] **E9** p. 11: "reviewed literatures" → "reviewed literature"
- [x] **E10** p. 13: "(CNN and RNN))" → one closing parenthesis
- [x] **E11** p. 15: "interruptions outage ... City ,rather" → "interruptions ... City, rather"
- [x] **E12** p. 17: "systems.." → one period
- [x] **E13** p. 19: Remove the duplicated boosting sentence
- [x] **E14** p. 23: "a 85%" → "an 85%"
- [x] **E15** p. 24: Remove the duplicated "The model sequentially builds..." sentence
- [x] **E16** p. 25: SHAP formula: remove the stray "="
- [x] **E17** p. 33: "summarized for and summarized per ... barangays.." → fix
- [x] **E18** p. 33: "These includes" → "These include"
- [x] **E19** p. 35: Make "PALECO data request and service advisories." a run-in heading
- [x] **E20** p. 37: Remove the duplicated "weather variables include(s)" sentence
- [x] **E21** p. 37: "the datasets was" → "were"
- [x] **E22** p. 37: "utility equipments" → "utility equipment"
- [x] **E23** p. 50: F1 formula: label "F2" → "F1", and add "2 ×"
- [x] **E24** p. 51: Brier formula: remove the stray "="
- [x] **E25** p. 51: Add the missing final period after "(Putra et al., 2025)"
- [x] **E26** p. 54: "RESULT AND DISCUSSION" → "RESULTS AND DISCUSSION"
- [x] **E27** p. 54: Add the missing period after "3.10%"
- [x] **E28** p. 65: Restore the bullet on the first XGBoost line under Table 5.6c
- [x] **E29** p. 73: "Figure 5.6 and Table 5.9 shows" → "show"
- [x] **E30** p. 59: "metrics that was used" → "were used"

## G. Metrics and methods introduced before use

- [x] **G1a** p. 3: Research question 2: add average precision (PR-AUC)
- [x] **G1b** p. 4: Objective 2: add average precision (PR-AUC)
- [x] **G1c** p. 4: Scope 1.4: add average precision
- [x] **G1d** p. 50: Data Analysis Plan: add an Average Precision row
- [x] **G1e** p. 49: Step 5: add average precision
- [ ] **G1f** Throughout: use one name, "average precision (PR-AUC)", consistently
- [x] **G2** Data Analysis Plan and 1.6: define specificity, TN / (TN + FP)
- [x] **G3** Data Analysis Plan: define the Brier skill score
- [x] **G4** Data Analysis Plan: add a paragraph on the day-block bootstrap 95% CIs
- [x] **G5a** Data Analysis Plan: add a paragraph on the ablation procedure (Objective 4)
- [x] **G5b** Explain that "lagged meteorological" = 12 lagged weather + 3 wet-weather history (15 inputs)
- [x] **G6** Data Analysis Plan: one sentence defining TP, FP, FN, TN
- [ ] **G7** p. 28: Conceptual framework output: add AP, reliability diagram, ablation, baselines
- [x] **G8** p. 49: Rewrite Step 5 to summarize all evaluation methods
- [x] **G9** Throughout: use "AUC-ROC" or "ROC-AUC", not both
- [x] **G10** pp. 3, 4, 74: Use the same wording for Objective 4 in RQ4, Obj. 4 and the 5.7 title
- [x] **G11** p. 3: Research question 3: add outage-history features
- [ ] **G12** pp. 4, 27–28: List the same five data sources in 1.4, 4.1 and 4.2
- [ ] **G13** Mention the 3-seed ensemble in 4.1 or 4.2
- [ ] **G14** (Optional) Add Section 3.4, Probability Calibration and Decision Thresholds

## H. New items found on 2026-11-13

- [x] **H1** *(intentional: probability output and calibration are the main evaluation, so the matrix stays out)* Chapter 5: the confusion matrix (old Table 5.6) and its paragraph were removed. Confirm this is intended; the TN count (2,385) and specificity sentence are now only in Table 5.6c's specificity column
- [ ] **H2** Appendices C and D still contain "*Insert SOA*" and "*Insert Receipt*" placeholders, and Appendix E (and possibly later appendices) still has "*Insert Evidence*"
- [ ] **H3** Remove the "# Tab 1" heading artifact at the top of the document, if it appears in the exported PDF
- [ ] **H4** Appendix lettering clash *(now: "Appendix C" Certification still duplicates C; "Appendix E" appears twice)*: "Appendix C" and "Appendix D" appear twice (SOA / Receipt, and the Certification pages at the end); renumber so each letter is used once (e.g., Certification pages → Appendix M and N)
