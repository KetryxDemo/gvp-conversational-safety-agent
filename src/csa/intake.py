"""Intake form populator (CSA-SW-06).

Maps detection output onto an E2B(R3)-aligned intake form. Every populated value carries the
transcript span it came from; fields without evidence stay empty and are listed as unsourced.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .classifier import classify
from .dayzero import compute
from .detection import detect

FORM_FIELDS = [
    "patient.characteristics",      # E2B D.
    "primarysource.reporter",       # E2B C.2
    "drug.medicinalproduct",        # E2B G.k.2
    "reaction.primarysourcereaction",  # E2B E.i.1
    "receipt.dayzero",              # E2B C.1.4
    "csa.classification",
]


@dataclass
class FieldValue:
    value: str
    source_span: Optional[tuple]  # (start, end) in redacted text, or None for derived metadata


@dataclass
class IntakeForm:
    fields: Dict[str, FieldValue] = field(default_factory=dict)
    unsourced_fields: List[str] = field(default_factory=list)


def populate(redacted_text: str, interaction) -> IntakeForm:
    det = detect(redacted_text)
    crit = det["criteria"]
    form = IntakeForm()
    mapping = {
        "patient.characteristics": crit["patient"],
        "primarysource.reporter": crit["reporter"],
        "drug.medicinalproduct": crit["product"],
        "reaction.primarysourcereaction": crit["event"],
    }
    for name, span in mapping.items():
        if span is None:
            form.unsourced_fields.append(name)
        else:
            form.fields[name] = FieldValue(span.text, (span.start, span.end))
    clock = compute(interaction.interaction_at)
    form.fields["receipt.dayzero"] = FieldValue(clock.day_zero.isoformat(), None)
    labels = sorted(classify(redacted_text))
    if labels:
        form.fields["csa.classification"] = FieldValue(", ".join(labels), None)
    else:
        form.unsourced_fields.append("csa.classification")
    return form
