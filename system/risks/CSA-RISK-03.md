---
itemId: CSA-RISK-03
itemType: Risk
itemIsRiskControlledBy: CSA-SW-04, CSA-RQ-05, CSA-RQ-08
Hazard type: Data
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: High
---


# Special situation not recognised

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: special situation not recognised.

### Hazard

Exposure during pregnancy, medication error or off-label use is mentioned without an adverse reaction and is not flagged.

### Hazardous situation

Required special-situation follow-up (e.g. pregnancy outcome) is never started.

### Harm

Missing pregnancy-outcome data; unrecognised medication-error patterns.

### Risk controls description

Dedicated special-situation lexicon independent of event detection (CSA-SW-04); human review of all flagged interactions (CSA-RQ-08).
