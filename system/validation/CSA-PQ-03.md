---
itemId: CSA-PQ-03
itemType: Test Case
Test type: Validation
itemTests: CSA-RQ-12
---


# AE-detection sensitivity on the locked validation set

## Item fields

### Description

Performance qualification (PQ) / user acceptance test executed by a trained PV case processor in the validated PQ
environment, using scripted synthetic interactions only (no real patient data).

### Steps

1. Confirm the registry shows csa-model 1.0.0 as LOCKED.
2. Run the validation harness against the locked set `tests/fixtures/validation_set.json` (200 annotated
   synthetic transcripts, 120 containing an AE).
3. Record sensitivity, specificity and the list of missed AEs.
4. Attempt to run the harness with an unregistered model version; confirm it is refused.

### Expected behavior

Sensitivity >= 95%; unregistered versions refused.
