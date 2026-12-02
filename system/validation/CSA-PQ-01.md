---
itemId: CSA-PQ-01
itemType: Test Case
Test type: Validation
itemTests: CSA-RQ-01, CSA-RQ-02, CSA-RQ-03, CSA-RQ-04, CSA-RQ-05, CSA-RQ-06, CSA-RQ-07, CSA-RQ-08, CSA-RQ-09
---


# End-to-end PSP call: detection, reviewer confirmation and intake export

## Item fields

### Description

Performance qualification (PQ) / user acceptance test executed by a trained PV case processor in the validated PQ
environment, using scripted synthetic interactions only (no real patient data).

### Steps

1. In the PQ environment, play scripted call PQ-CALL-07 (a 34-year-old patient enrolled in the Velantra support
   programme reports severe dizziness two days after starting Velantra 20 mg, and mentions she is 6 weeks pregnant).
2. Confirm the interaction appears in the review queue with an integrity hash.
3. Open the case; verify identifiers are redacted and the reporter contact is visible only in the vault panel.
4. Verify the four ICSR criteria are highlighted with evidence spans.
5. Verify classifications: Adverse Event + Special Situation (exposure during pregnancy).
6. Verify Day 0 equals the call date and both due dates are displayed.
7. Verify every pre-filled intake field links to a transcript span; unsourced fields are flagged.
8. Attempt export before signing; confirm it is refused.
9. Sign with meaning *Confirmed as valid ICSR*; export; confirm the payload reaches the safety-database test endpoint.

### Expected behavior

The case is exported only after signature; all checks in steps 2-8 hold.
