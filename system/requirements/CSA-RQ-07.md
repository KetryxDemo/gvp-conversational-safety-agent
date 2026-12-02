---
itemId: CSA-RQ-07
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: GVP-VI-VALID, GVP-VI-DATA
---


# Pre-populate an E2B(R3)-aligned safety intake form with every value sourced

The system shall pre-populate the safety intake form (patient, reporter, suspect product, event verbatim, onset, Day 0, classification) using E2B(R3)-aligned field names. Every pre-populated value shall carry a link to the transcript span it came from, and any field without source evidence shall be left empty and flagged.

## Item fields

### Rationale

Prevents hallucinated values entering an ICSR. The reviewer can check every value against its source.
