# Architecture notes (not a controlled item)

This page is informal engineering documentation. It intentionally has no Ketryx frontmatter and lives outside the
scanned folders, so it must never appear as an item in Ketryx.

Pipeline: ingestion -> redaction -> criteria detection -> classification -> Day-0 clock -> intake form ->
review queue (e-signature) -> export to the safety database. Every step writes to the audit trail.
