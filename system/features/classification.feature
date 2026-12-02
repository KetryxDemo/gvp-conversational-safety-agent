Feature: Event classification (CSA-SW-04)
  Detections are classified as Adverse Event, Product Quality Complaint and/or Special Situation.

  @id:CSA-OQ-06 @tests:CSA-SW-04
  Scenario: A device defect that caused a reaction is classified as both PQC and AE
    Given the redacted text "The Dulcimab syringe was leaking and I got an injection site reaction afterwards."
    When the interaction is classified
    Then the classifications include "Product Quality Complaint"
    And the classifications include "Adverse Event"

  @id:CSA-OQ-07 @tests:CSA-SW-04
  Scenario: Exposure during pregnancy is flagged as a special situation without an adverse reaction
    Given the redacted text "I took Velantra for three weeks before I found out I was pregnant. Everything seems fine so far."
    When the interaction is classified
    Then the classifications include "Special Situation"
    And the special situations include "exposure during pregnancy"
    And the classifications do not include "Adverse Event"
