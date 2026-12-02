---
itemId: CSA-RISK-01
itemType: Risk
itemIsRiskControlledBy: CSA-SW-03, CSA-SW-07, CSA-RQ-08, CSA-RQ-12
Hazard type: Data
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): High
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: High
---


# Missed adverse event (false negative detection)

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: missed adverse event (false negative detection).

### Hazard

Model does not flag an interaction that contains a reportable adverse reaction.

### Hazardous situation

A valid ICSR is never created; the MAH fails to report within GVP time frames and the safety signal is weakened.

### Harm

Under-reporting of an adverse reaction; delayed signal detection; regulatory non-compliance.

### Risk controls description

Recall-weighted thresholds and >=95% sensitivity release gate on the locked validation set (CSA-RQ-12); every interaction with any safety cue goes to human review (CSA-RQ-08); monthly reconciliation of interactions against cases.
