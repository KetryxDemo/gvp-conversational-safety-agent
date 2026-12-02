---
itemId: CSA-RISK-05
itemType: Risk
itemIsRiskControlledBy: CSA-SW-06, CSA-SW-07, CSA-RQ-09
Hazard type: Data
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: Medium
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: Low
---


# Unsourced or hallucinated value on the intake form

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: unsourced or hallucinated value on the intake form.

### Hazard

The intake form is populated with a value (e.g. dose, onset) that does not appear in the transcript.

### Hazardous situation

An inaccurate ICSR is transmitted to the safety database and onward to regulators.

### Harm

Inaccurate safety data; misleading signal assessment.

### Risk controls description

Every field must carry a source span or stay empty (CSA-SW-06); the reviewer verifies values before e-signature (CSA-SW-07, CSA-RQ-09).
