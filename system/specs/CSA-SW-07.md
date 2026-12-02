---
itemId: CSA-SW-07
itemType: Software Item Spec
itemFulfills: CSA-RQ-08, CSA-RQ-09, CSA-RQ-10
Software item type: Safety
---


# Review queue and e-signature service

## Item fields

### Description

Holds every detection in the case-processor queue. `export()` refuses any case without a signature. `sign()` binds user, UTC time and meaning (`CONFIRMED` / `REJECTED`) to the case. `override()` requires a non-empty reason and stores the old and new value as monitoring evidence. There is no autonomous submission path.

Implementation: `src/csa/review.py`

### Inputs

Detections; reviewer identity and credentials; override values and reasons.

### Outputs

Signed case; export payload for the safety database; override log.
