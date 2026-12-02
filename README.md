# Conversational Safety Agent (CSA)

A GxP-validated AI agent that detects adverse events, product quality complaints and special situations in
patient-support-programme conversations and routes them to qualified pharmacovigilance reviewers (EU GVP Module VI).

**Everything in the validation record lives in this repository** and is read by Ketryx as git-based configuration
items:

| Folder | Ketryx item type | Ketryx project |
|---|---|---|
| `system/intended-use/` | Requirement (Intended use) | Conversational Safety Agent |
| `system/requirements/` | Requirement (Functional) | Conversational Safety Agent |
| `system/specs/` | Software Item Spec | Conversational Safety Agent |
| `system/risks/` | Risk | Conversational Safety Agent |
| `system/features/*.feature` | Test Case (automated OQ, one per scenario) | Conversational Safety Agent |
| `system/validation/` | Test Case + Test Execution (manual PQ) | Conversational Safety Agent |
| `standards/eu-gvp/` | Requirement (Regulatory) | EU GVP Module VI (compliance framework) |
| `standards/gamp5/` | Requirement (Regulatory) | GAMP 5 (compliance framework) |
| `standards/fda-ai/` | Requirement (Regulatory) | FDA Good AI Practice (compliance framework) |

Automated OQ results reach Ketryx from CI (`.github/workflows/ketryx-ci.yml`) as test executions.

All transcripts in this repository are synthetic. No real patient data is stored here.

## Run the OQ suite locally

```bash
pip install -r requirements-dev.txt
mkdir -p reports && pytest --cucumberjson=reports/oq-cucumber.json
```
