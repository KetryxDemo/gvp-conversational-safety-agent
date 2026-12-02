---
itemId: CSA-RISK-06
itemType: Risk
itemIsRiskControlledBy: CSA-SW-02, CSA-SW-08, CSA-RQ-02, CSA-RQ-12
Hazard type: Security/Cyber
System categories: Software, Clinical
Risk assessment methodologies: FMEA
Initial likelihood of occurrence (P1): Low
Initial likelihood of harm (P2): High
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Low
Residual severity: Medium
---


# Unvalidated model version in production or patient identifiers exposed to the model

## Item fields

### Description

GVP failure mode for the Conversational Safety Agent: unvalidated model version in production or patient identifiers exposed to the model.

### Hazard

A model update is deployed without validation, or transcripts reach the model with direct identifiers.

### Hazardous situation

Detections are produced by an unvalidated system; personal data is processed beyond its purpose.

### Harm

Loss of validated state; data-protection breach.

### Risk controls description

Locked model registry refuses unknown versions (CSA-SW-08); redaction before model processing (CSA-SW-02).
