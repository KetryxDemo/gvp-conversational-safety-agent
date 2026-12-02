Feature: Day-0 reporting clock (CSA-SW-05)
  Day 0 is the date the vendor received the information, regardless of when the CSA processed it.

  @id:CSA-OQ-08 @tests:CSA-SW-05
  Scenario: Day 0 is the interaction date even when processing happens two days later
    Given an interaction received at "2026-11-03T23:50:00+00:00"
    When the reporting clock is computed at "2026-11-05T09:00:00+00:00"
    Then Day 0 is "2026-11-03"
    And the serious-case due date is "2026-11-18"
    And the non-serious-case due date is "2027-02-01"
