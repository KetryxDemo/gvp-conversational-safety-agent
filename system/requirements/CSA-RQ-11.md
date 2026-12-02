---
itemId: CSA-RQ-11
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: GAMP-AUDIT, GAMP-ALCOA, GVP-VI-DATA
---


# Keep an immutable audit trail of every action with user, timestamp and model version

The system shall record every create, modify, classify, sign and export action in an append-only, tamper-evident audit trail capturing user, date-time (UTC), action, old and new values and the model version that produced the proposal.

## Item fields

### Rationale

21 CFR 11.10(e) audit-trail requirement. It also lets every detection be traced to a validated model.
