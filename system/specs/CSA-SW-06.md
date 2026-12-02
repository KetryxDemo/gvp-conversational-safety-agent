---
itemId: CSA-SW-06
itemType: Software Item Spec
itemFulfills: CSA-RQ-07
Software item type: Function
---


# Intake form populator

## Item fields

### Description

Maps detector and classifier output onto the E2B(R3)-aligned intake form (patient characteristics, primary source/reporter, drug, reaction verbatim, Day 0, classification). Every populated field records its `source_span`. Fields with no evidence stay empty and are listed in `unsourced_fields` for the reviewer.

Implementation: `src/csa/intake.py`

### Inputs

Criteria map; classifications; Day-0 output.

### Outputs

IntakeForm {fields{name -> value, source_span}, unsourced_fields[]}.
