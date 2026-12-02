"""Day-0 clock service (CSA-SW-05).

Day 0 is the date the vendor (acting for the MAH) first received the minimum information:
the interaction date, never the CSA processing date. Due dates follow EU GVP Module VI:
15 calendar days for serious and 90 calendar days for non-serious valid ICSRs. The
seriousness decision itself is made by the human reviewer.
"""
from dataclasses import dataclass
from datetime import date, datetime, timedelta


@dataclass
class Clock:
    day_zero: date
    due_serious: date
    due_non_serious: date


def compute(interaction_at: datetime, processed_at: datetime = None) -> Clock:  # processed_at deliberately unused
    d0 = interaction_at.date()
    return Clock(day_zero=d0, due_serious=d0 + timedelta(days=15), due_non_serious=d0 + timedelta(days=90))
