---
itemId: CSA-SW-02
itemType: Software Item Spec
itemFulfills: CSA-RQ-02
Software item type: Security
---


# PHI redaction module

## Item fields

### Description

Pattern- and dictionary-based recogniser for direct identifiers (names after self-identification phrases, phone numbers, e-mail addresses, dates of birth, street addresses). It replaces each identifier with a typed token (`[NAME]`, `[PHONE]`...) and moves the reporter's contact details into a restricted vault keyed by interaction ID.

Implementation: `src/csa/redaction.py`

### Inputs

Interaction text.

### Outputs

Redacted text; vault entry {reporter name, phone, email}, readable only by the `case_processor` role.
