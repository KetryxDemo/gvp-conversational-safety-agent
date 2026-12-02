---
itemId: CSA-RQ-12
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: FDAAI-CREDIBILITY, FDAAI-COU, GAMP-AI
---


# Run only the locked, validated model version with AE-detection sensitivity of at least 95%

The system shall refuse to process interactions with any model version that is not locked in the model registry. The locked version shall demonstrate AE-detection sensitivity of at least 95% on the locked validation set (200 annotated synthetic transcripts) before release.

## Item fields

### Rationale

The context of use favours recall: a missed AE is a patient-safety and compliance failure, while a false positive costs reviewer time.
