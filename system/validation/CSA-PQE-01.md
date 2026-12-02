---
itemId: CSA-PQE-01
itemType: Test Execution
itemExecutes: CSA-PQ-01
Test result: Pass
Test environments: PQ environment (csa-pq.internal), csa-model 1.0.0
---


# Execution: End-to-end PSP call: detection, reviewer confirmation and intake export

## Item fields

### Description

Manual PQ execution for version 1.0.0, recorded by the executing case processor and committed to the validation
record in git.

### Observed behavior

All steps behaved as expected. Export refused before signature (step 8); after signature the payload arrived at the test endpoint with signature metadata attached.
