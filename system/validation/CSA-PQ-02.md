---
itemId: CSA-PQ-02
itemType: Test Case
Test type: Validation
itemTests: CSA-RQ-10, CSA-RQ-11
---


# Reviewer override is captured with a reason and visible in the audit trail

## Item fields

### Description

Performance qualification (PQ) / user acceptance test executed by a trained PV case processor in the validated PQ
environment, using scripted synthetic interactions only (no real patient data).

### Steps

1. Load scripted chat PQ-CHAT-03 (patient reports a cracked autoinjector, no injury).
2. The system proposes Product Quality Complaint + Adverse Event.
3. Remove the Adverse Event label without a reason; confirm the change is refused.
4. Remove it with reason "No adverse reaction described - device defect only"; confirm accepted.
5. Open the audit trail; verify the entry shows user, UTC time, old/new value, reason and model version.
6. Run the audit-chain verification report; confirm the chain is intact.

### Expected behavior

Overrides need a reason; the audit trail records the full change; the chain verification passes.
