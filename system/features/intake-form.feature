Feature: Intake form pre-population (CSA-SW-06)
  Every pre-filled value links to its transcript evidence; nothing is invented.

  @id:CSA-OQ-09 @tests:CSA-SW-06
  Scenario: Missing reporter information is left empty and flagged instead of being invented
    Given a "chat" transcript from programme "HUB-REN-02" received at "2026-11-10T10:00:00+00:00" reading "My father started Renzapine and has had headaches since."
    When the interaction is ingested
    And the intake form is populated
    Then the form field "primarysource.reporter" is empty and listed as unsourced
    And the form field "drug.medicinalproduct" has the value "Renzapine" with a source span
    And the form field "reaction.primarysourcereaction" has the value "headache" with a source span
    And the form field "receipt.dayzero" has the value "2026-11-10"
