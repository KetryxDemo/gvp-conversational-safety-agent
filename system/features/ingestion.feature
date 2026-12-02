Feature: Interaction ingestion and integrity (CSA-SW-01)
  Each transcript is sealed with a SHA-256 hash at ingestion so any later change is detectable.

  @id:CSA-OQ-01 @tests:CSA-SW-01
  Scenario: Ingested transcript is sealed with an integrity hash and tampering is detected
    Given a "phone" transcript from programme "PSP-VEL-01" received at "2026-11-03T14:20:00+00:00" reading "This is Marcus, I'm calling about my mother. She started Velantra last week and now has a rash."
    When the interaction is ingested
    Then the interaction carries the SHA-256 hash of the original text
    And integrity verification passes
    When the stored text is altered after ingestion
    Then integrity verification fails
