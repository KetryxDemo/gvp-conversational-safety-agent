---
itemId: CSA-RQ-01
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: GVP-VI-DATA, GAMP-ALCOA
---


# Ingest each interaction with source metadata and an integrity hash

The system shall ingest each interaction transcript together with its channel, programme identifier, interaction date-time and source-system reference, and shall compute a SHA-256 integrity hash at ingestion so any later alteration of the source text is detectable.

## Item fields

### Rationale

ALCOA+ requires records to be attributable, original and accurate. The hash proves the transcript reviewed is the transcript received.
