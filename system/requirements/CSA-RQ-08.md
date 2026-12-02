---
itemId: CSA-RQ-08
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: FDAAI-HUMAN, GAMP-RISK
---


# Route every detection to a human case-processor queue and never submit autonomously

The system shall route every detection, including low-confidence detections, to the case-processor review queue. It shall provide no path that transmits a case to the safety database without a confirmed human review.

## Item fields

### Rationale

Human oversight is the primary control for model error in a patient-safety context.
