---
itemId: CSA-RQ-10
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: FDAAI-DATA, GAMP-AI, GAMP-CHANGE
---


# Record reviewer overrides with a reason and never retrain on production data

When the reviewer changes a classification or field value proposed by the system, the system shall require a reason and record it. Production data and overrides shall not be used to retrain the model. Overrides are reported as performance-monitoring evidence for the next controlled model release.

## Item fields

### Rationale

Keeps the validated model state fixed between releases and turns reviewer corrections into monitoring data.
