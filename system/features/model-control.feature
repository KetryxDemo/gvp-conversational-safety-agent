Feature: Locked model version (CSA-SW-08, CSA-SW-03)
  Only the locked, validated model version may process interactions.

  @id:CSA-OQ-12 @tests:CSA-SW-08 @tests:CSA-SW-03
  Scenario: Locked model meets the sensitivity gate and unregistered versions are refused
    Given the locked validation set "tests/fixtures/validation_set.json"
    When AE-detection sensitivity is measured for the current model
    Then the sensitivity is at least 0.95
    And model version "csa-model 1.0.0" can be locked in the registry
    And processing with model version "csa-model 1.1.0-rc1" is refused
