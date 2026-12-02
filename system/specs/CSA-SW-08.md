---
itemId: CSA-SW-08
itemType: Software Item Spec
itemFulfills: CSA-RQ-11, CSA-RQ-12
Software item type: Security
---


# Audit trail and model registry

## Item fields

### Description

Append-only, hash-chained audit log (each entry hashes the previous one) plus a model registry holding the locked model version and its validation metrics. The pipeline refuses to run with an unlocked or unknown model version.

Implementation: `src/csa/audit.py`

### Inputs

Actions from every CSA component; model version metadata and validation results.

### Outputs

Audit entries {seq, ts, user, action, old, new, model_version, prev_hash, hash}; `verify_chain()`; locked model record.
