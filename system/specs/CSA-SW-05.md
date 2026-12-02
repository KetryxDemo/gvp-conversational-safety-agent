---
itemId: CSA-SW-05
itemType: Software Item Spec
itemFulfills: CSA-RQ-06
Software item type: Function
---


# Day-0 clock service

## Item fields

### Description

Derives Day 0 from the interaction date-time recorded by the vendor system (not the CSA processing time) and computes the 15-calendar-day and 90-calendar-day reporting due dates for display to the reviewer.

Implementation: `src/csa/dayzero.py`

### Inputs

Interaction metadata; processing time.

### Outputs

Day 0 (date); due_serious = Day 0 + 15; due_non_serious = Day 0 + 90.
