---
itemId: CSA-SW-01
itemType: Software Item Spec
itemFulfills: CSA-RQ-01
Software item type: Function
---


# Interaction ingestion service

## Item fields

### Description

Receives transcripts from the PSP / hub telephony and chat platforms through channel adapters, normalises them to the CSA interaction schema and seals each record with a SHA-256 hash of the original text.

Implementation: `src/csa/ingestion.py`

### Inputs

Transcript text; channel (phone, chat, email); programme ID; interaction date-time (vendor clock, UTC); source reference.

### Outputs

Interaction record {id, metadata, text, sha256}; `verify()` re-hashes and fails on any alteration.
