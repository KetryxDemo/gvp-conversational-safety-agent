---
itemId: CSA-RISK-04
itemType: Risk
itemIsRiskControlledBy: CSA-SW-05, CSA-SW-08, CSA-RQ-06
Hazard type: Data
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): High
Initial severity: Medium
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: Medium
---


# Incorrect Day 0

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: incorrect day 0.

### Hazard

Day 0 is taken from CSA processing time or a delayed batch import instead of the vendor's interaction date.

### Hazardous situation

The 15-day expedited deadline is calculated late and breached.

### Harm

Late expedited reporting to EudraVigilance; inspection finding.

### Risk controls description

Day 0 derived only from the vendor interaction timestamp (CSA-SW-05); timestamps captured in the audit trail (CSA-SW-08).
