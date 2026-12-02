---
itemId: CSA-SW-04
itemType: Software Item Spec
itemFulfills: CSA-RQ-04, CSA-RQ-05
Software item type: Safety
---


# Event classifier

## Item fields

### Description

Assigns one or more classifications (Adverse Event, Product Quality Complaint, Special Situation) using the detector output and a product-quality lexicon (device defect, packaging, appearance, taste/odour). Special situations are sub-typed: pregnancy/breastfeeding, paediatric/elderly use, overdose, abuse, misuse, off-label use, medication error, occupational exposure, lack of efficacy.

Implementation: `src/csa/classifier.py`

### Inputs

Redacted text; criteria map.

### Outputs

Set of classifications; list of special-situation sub-types with evidence spans.
