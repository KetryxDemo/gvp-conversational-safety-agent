Feature: ICSR minimum criteria detection (CSA-SW-03)
  A report is potentially valid only when reporter, patient, suspect product and adverse reaction are all present.

  @id:CSA-OQ-04 @tests:CSA-SW-03
  Scenario: All four minimum criteria are detected with evidence spans
    Given the redacted text "This is [NAME], I'm calling about my mother. She started Velantra last week and now has a rash and nausea."
    When the ICSR criteria are detected
    Then the "reporter" criterion is detected with an evidence span
    And the "patient" criterion is detected with an evidence span
    And the "product" criterion is detected with an evidence span
    And the "event" criterion is detected with an evidence span
    And the interaction is flagged as potentially valid

  @id:CSA-OQ-05 @tests:CSA-SW-03
  Scenario: An interaction without an adverse reaction is not flagged as a valid ICSR
    Given the redacted text "I am calling to ask when my next Velantra refill will ship."
    When the ICSR criteria are detected
    Then the "event" criterion is not detected
    And the interaction is not flagged as potentially valid
