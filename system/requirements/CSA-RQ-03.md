---
itemId: CSA-RQ-03
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: GVP-VI-VALID
---


# Detect the four minimum criteria of a valid ICSR with transcript evidence

The system shall detect the presence of the four minimum criteria for a valid individual case safety report (an identifiable reporter, an identifiable patient, at least one suspected medicinal product and at least one suspected adverse reaction). For each criterion it shall return the character span of the supporting evidence in the transcript, and it shall flag an interaction as *potentially valid* only when all four are present.

## Item fields

### Rationale

A case is only reportable when the four elements are known. Evidence spans make each detection reviewable.
