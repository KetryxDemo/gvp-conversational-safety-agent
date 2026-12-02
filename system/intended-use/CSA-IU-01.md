---
itemId: CSA-IU-01
itemType: Requirement
Requirement type: Intended use
Context: Regulatory
Relevant standards: EU GVP Module VI; GAMP 5 (2nd ed.); 21 CFR Part 11; EU Annex 11
---


# Detect and route potential adverse events from patient-support conversations for qualified PV review

The Conversational Safety Agent (CSA) analyses recorded and transcribed interactions from patient-support
programmes (PSPs), hub and specialty-pharmacy services and medical-information contact centres for marketed
medicinal products. It detects potential **adverse events (AE)**, **product quality complaints (PQC)** and
**special situations**, highlights the supporting transcript evidence, and pre-populates a safety intake form.

Every detection is routed to a qualified pharmacovigilance (PV) case processor, who confirms or rejects it with an
electronic signature before anything is transmitted to the marketing authorisation holder's (MAH) safety database.

## Item fields

### Rationale

Solicited reports from patient-support programmes must be collected, validated and reported within the EU GVP Module VI
time frames, and the MAH remains accountable for safety information that reaches its vendors. Manual review of every
interaction does not scale and is itself a source of missed or late reports. The CSA is a GxP computerised system: it
directly supports pharmacovigilance obligations (patient safety, data integrity). It is validated under GAMP 5 as a
**Category 5** system because of its custom AI component.

**Boundaries of use**

- The CSA does **not** assess causality or seriousness for regulatory purposes. Those are human medical judgements.
- The CSA **never** submits a case autonomously. A signed human confirmation is always required.
- The CSA processes de-identified text only. Patient identifiers are redacted before any model processing.
- Users: trained PV case processors and PV quality reviewers at the MAH or its contracted PV service provider.
