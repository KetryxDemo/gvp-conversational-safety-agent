---
itemId: CSA-RQ-02
itemType: Requirement
Requirement type: Functional
Context: Regulatory
itemHasParent: CSA-IU-01
itemFulfills: GVP-VI-PRIV, GAMP-RBAC
---


# Redact patient identifiers before model processing while retaining reporter contact for follow-up

The system shall redact direct patient identifiers (names, phone numbers, e-mail addresses, dates of birth, addresses) from the text passed to the detection model. It shall store the reporter's contact details in a restricted vault accessible only to the case-processor role, for follow-up.

## Item fields

### Rationale

Data minimisation under GDPR and GVP Module VI personal-data provisions, without losing the ability to follow up.
