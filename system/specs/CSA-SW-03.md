---
itemId: CSA-SW-03
itemType: Software Item Spec
itemFulfills: CSA-RQ-03, CSA-RQ-12
Software item type: Safety
---


# ICSR criteria detector

## Item fields

### Description

Detects the four minimum criteria (reporter, patient, suspect product, adverse reaction) in redacted text using the locked model version's lexicons for products and MedDRA-aligned event terms. It returns each criterion with the evidence span (start, end, text) and a `potentially_valid` flag that is true only when all four are present.

Implementation: `src/csa/detection.py`

### Inputs

Redacted text; locked model version.

### Outputs

Criteria map {reporter, patient, product, event} -> evidence span or null; potentially_valid boolean.
