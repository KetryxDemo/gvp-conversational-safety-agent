---
itemId: CSA-RISK-02
itemType: Risk
itemIsRiskControlledBy: CSA-SW-04, CSA-SW-07, CSA-RQ-04
Hazard type: Data
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: Medium
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: Medium
---


# Adverse event misclassified as product quality complaint (or vice versa)

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: adverse event misclassified as product quality complaint (or vice versa).

### Hazard

A combined AE + PQC report is classified with only one label.

### Hazardous situation

Case is routed only to the quality team, so the AE part is reported late or not at all.

### Harm

Late reporting of an adverse reaction; incomplete product quality investigation.

### Risk controls description

Multi-label classification (CSA-SW-04); reviewer confirms all labels before signature (CSA-SW-07).
