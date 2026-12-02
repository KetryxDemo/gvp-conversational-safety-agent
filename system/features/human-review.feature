Feature: Human review and electronic signature (CSA-SW-07)
  No case leaves the CSA without a signed human decision; overrides need a reason.

  @id:CSA-OQ-10 @tests:CSA-SW-07
  Scenario: Export is refused until the case processor signs
    Given a detected case "CASE-0001" in the review queue
    When export of "CASE-0001" is attempted
    Then the export is refused because no signature is present
    When "pv.processor1" signs "CASE-0001" with meaning "CONFIRMED"
    And export of "CASE-0001" is attempted
    Then the export succeeds with signature meaning "Confirmed as valid ICSR" by "pv.processor1"

  @id:CSA-OQ-11 @tests:CSA-SW-07
  Scenario: Reviewer override requires a reason and is logged
    Given a detected case "CASE-0002" in the review queue
    When "pv.processor1" overrides "classification" on "CASE-0002" to "Product Quality Complaint" without a reason
    Then the override is refused
    When "pv.processor1" overrides "classification" on "CASE-0002" to "Product Quality Complaint" with reason "No adverse reaction described"
    Then the audit trail contains an override entry with the reason "No adverse reaction described"
