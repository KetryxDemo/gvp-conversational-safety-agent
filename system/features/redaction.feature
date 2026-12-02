Feature: PHI redaction (CSA-SW-02)
  Direct identifiers are removed before model processing; reporter contact is vaulted for follow-up.

  @id:CSA-OQ-03 @tests:CSA-SW-02
  Scenario: Identifiers are redacted and reporter contact is available only to case processors
    Given a "phone" transcript from programme "PSP-VEL-01" received at "2026-11-03T14:20:00+00:00" reading "Hi, my name is Dana Whitfield, you can reach me at 555-201-3344 or dana.w@example.com. I took Velantra and felt dizzy."
    When the interaction is ingested
    And the transcript is redacted
    Then the redacted text does not contain "Dana Whitfield"
    And the redacted text does not contain "555-201-3344"
    And the redacted text does not contain "dana.w@example.com"
    And a "case_processor" can read the reporter phone "555-201-3344" from the vault
    And a "medical_reviewer" cannot read the vault
