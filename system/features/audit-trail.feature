Feature: Audit trail (CSA-SW-08)
  Every action is recorded in an append-only, hash-chained audit trail (21 CFR 11.10(e)).

  @id:CSA-OQ-02 @tests:CSA-SW-08
  Scenario: Audit trail records user, time and model version and detects modification
    Given an empty audit trail
    When user "pv.processor1" records action "classify" changing "none" to "Adverse Event" with model "csa-model 1.0.0"
    And user "pv.processor1" records action "sign" changing "none" to "Confirmed as valid ICSR" with model "csa-model 1.0.0"
    Then every audit entry has a user, a UTC timestamp and the model version
    And the audit chain verifies
    When audit entry 1 is edited after the fact
    Then the audit chain verification fails
