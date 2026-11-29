# Page numbers for the manual TOC and lists (updated 2026-11-29)

Source: PDF export of the current thesis Google Doc (117 pages; body starts at PDF page 12 = page 1).
Valid only until the body is edited again; re-export and re-check after changes that add or remove lines.

## Table of contents
```
CHAPTER I: INTRODUCTION........................................................................1
1.1 Background of the Study....................................................................1
1.2 Statement of the Problem...................................................................3
1.3 Research Objectives........................................................................3
1.4 Scope and Limitations......................................................................4
1.5 Significance of the Study..................................................................6
1.6 Operational Definition of Terms............................................................7
CHAPTER II: REVIEW OF RELATED LITERATURE.......................................................9
2.1 Related Studies............................................................................9
2.2 Related Systems...........................................................................11
2.3 Synthesis.................................................................................14
CHAPTER III: THEORETICAL BACKGROUND...........................................................19
3.1 Decision Tree-Based Ensemble Learning.....................................................19
3.2 XGBoost (Extreme Gradient Boosting).......................................................21
3.3 Class Imbalance...........................................................................25
CHAPTER IV: METHODOLOGY.......................................................................27
4.1 Conceptual Framework......................................................................27
4.2 Research Design...........................................................................28
4.3 Ethical Considerations....................................................................28
4.4 Dataset Description.......................................................................29
4.5 Research Instruments......................................................................35
4.6 Model Development Instruments.............................................................36
4.7 Research Procedures.......................................................................37
4.8 Data Analysis Plan........................................................................50
4.9 Work Plan.................................................................................53
CHAPTER V: RESULTS AND DISCUSSION.............................................................56
5.1 Dataset Summary...........................................................................56
5.2 Feature Engineering Results...............................................................58
5.3 Model Development and Optimization (Objective 1)..........................................60
5.4 Predictive Performance of the Model (Objective 2).........................................61
5.4.1 Comparison with Baseline Models.........................................................64
5.5 Probability Calibration (Objective 2).....................................................69
5.6 SHAP-Based Feature Importance (Objective 3)...............................................71
5.6.1 Global Feature Importance...............................................................71
5.6.2 Contribution by Feature Group...........................................................74
5.6.3 Feature-Level Interpretation by Feature Group...........................................75
5.7 Contribution of Lagged and Cumulative Outage Features (Objective 4).......................76
5.8 Discussion................................................................................78
CHAPTER VI: CONCLUSION AND RECOMMENDATIONS....................................................81
6.1 Conclusions...............................................................................81
6.2 Recommendations...........................................................................82
REFERENCES....................................................................................84
APPENDICES....................................................................................88

APPENDICES entries:
Appendix A: Request Letter....................................................................88
Appendix B: Data Request Price Quotation (Initial)............................................89
Appendix C: SOA for Infrastructure Distribution...............................................90
Appendix D: PALECO Receipt....................................................................91
Appendix E-1: OpenMeteo Historical Weather API Query..........................................92
Appendix E-2: OpenMeteo Historical Weather Forecast API Query.................................93
Appendix F: Google Earth Engine Vegetation Data Extraction....................................94
Appendix G: Historical Outage Records Datasheet...............................................97
Appendix H: PALECO Infrastructure Distribution Map Sample.....................................98
Appendix I: OpenMeteo Historical Forecast Datasheet...........................................99
Appendix J: OpenMeteo Historical Weather Datasheet............................................99
Appendix K: GeoJSON Visualization of Puerto Princesa Barangay Boundaries.....................100
Appendix L: Vegetation Datasheet.............................................................101
Appendix M: Defense Revisions and Action-Taken Matrix........................................102
Appendix N: Ethics Review Exemption Form.....................................................104
Appendix O: Request for Proposal Defense.....................................................105
Appendix P: Certification of Readiness for Proposal Defense..................................106
```

## List of Figures
```
Figure 3.1 Ensemble Learning with Decision Trees Diagram......................................20
Figure 3.2 Schematic Illustration of XGBoost..................................................24
Figure 4.1 Conceptual Framework...............................................................27
Figure 4.2 Gantt Chart........................................................................54
Figure 5.1 ROC and Precision–Recall Curves of the Model.......................................63
Figure 5.2 Precision–Recall and ROC Curves of All Models (Test Period)........................68
Figure 5.3 Reliability Diagram of Predicted Outage Probabilities..............................70
Figure 5.4 SHAP Summary Bar Plot (Mean abs SHAP value)........................................71
Figure 5.5 SHAP Beeswarm Plot.................................................................73
Figure 5.6 SHAP Contribution by Feature Group.................................................74
```

## List of Tables
```
Table 2.1 Related Studies Comparison Matrix...................................................11
Table 2.2 Related System Comparison Matrix....................................................14
Table 2.3 Identified Gaps, and Corresponding Research Objectives..............................18
Table 4.1 List of Temporal Features...........................................................30
Table 4.2 Target-Day Forecast Weather Features................................................31
Table 4.3 Lagged and Cumulative Weather Features..............................................32
Table 4.4 Vegetation-Related Variable.........................................................33
Table 4.5 Outage History Features.............................................................34
Table 4.6 Infrastructure and Repair History Features..........................................35
Table 4.7 Rolling Validation Folds............................................................44
Table 4.8 Hyperparameter Search Ranges and Selected Values....................................47
Table 4.9 Evaluation Metrics..................................................................51
Table 5.1 Summary of the Final Dataset........................................................56
Table 5.2 Chronological Data Split............................................................57
Table 5.2b Rolling Validation Folds...........................................................57
Table 5.3 Feature Groups Used in the Model....................................................59
Table 5.4 Selected XGBoost Hyperparameters....................................................60
Table 5.5 Model Performance on Validation and Test Sets.......................................62
Table 5.6a Baseline Model Performance Across Four Rolling Validation Folds (2024–2025)........65
Table 5.6b Baseline Model Performance on the Held-Out 2026 Test Set...........................66
Table 5.6c Warning Results on the 2026 Test Set...............................................67
Table 5.6d Outages Captured Among the Highest-Risk Recloser-Days in 2026......................68
Table 5.7 Brier Scores and Brier Skill Score..................................................69
Table 5.8 Top 10 Features by Mean Absolute SHAP Value.........................................73
Table 5.9 Aggregated SHAP Contribution by Feature Group.......................................75
Table 5.10 Ablation Results on the Test Set...................................................76
Table 5.10b Change Relative to the Full Model.................................................77
Table 5.10c Supplementary Ablations on the Test Set...........................................78
```

Notes: Figure 5.4 is listed without the vertical bars in its title (use the full wording from the document). Table 5.6c is listed under its intended title; the caption in the document currently reads "Model Mean in Daily Operations".
