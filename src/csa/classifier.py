"""Event classifier (CSA-SW-04).

Multi-label classification into Adverse Event, Product Quality Complaint and Special Situation,
with special-situation sub-types as defined in EU GVP Module VI.
"""
from typing import Dict, List, Set

from .detection import EVENT_TERMS, PRODUCTS, _first_term

AE = "Adverse Event"
PQC = "Product Quality Complaint"
SS = "Special Situation"

PQC_TERMS = ["cracked", "broken", "leaking", "leaked", "discoloured", "discolored", "wrong color",
             "particles", "smelled", "smells", "tasted", "bent needle", "jammed", "would not click",
             "didn't click", "missing tablets", "damaged packaging", "seal was broken", "cloudy"]

SPECIAL_SITUATIONS: Dict[str, List[str]] = {
    "exposure during pregnancy": ["pregnant", "pregnancy", "expecting a baby"],
    "exposure during breastfeeding": ["breastfeeding", "nursing my baby"],
    "paediatric use": ["my son, who is 4", "my 6-year-old", "toddler", "infant", "my child"],
    "overdose": ["took double", "two doses", "too many", "overdose", "extra dose"],
    "abuse or misuse": ["crushed it", "snorted", "for fun", "to get high", "misuse"],
    "off-label use": ["for my migraines", "off-label", "not what it's prescribed for", "for my acne"],
    "medication error": ["wrong dose", "wrong medicine", "mixed up", "took my husband's", "dispensed the wrong"],
    "occupational exposure": ["spilled on my hands", "as a nurse i got", "while preparing it at work"],
    "lack of efficacy": ["isn't working", "is not working", "stopped working", "no effect", "doesn't work"],
}


def special_situations(text: str) -> List[str]:
    low = text.lower()
    return [k for k, cues in SPECIAL_SITUATIONS.items() if any(c in low for c in cues)]


def classify(text: str) -> Set[str]:
    labels: Set[str] = set()
    if _first_term(EVENT_TERMS, text):
        labels.add(AE)
    if _first_term(PQC_TERMS, text) and _first_term(PRODUCTS, text):
        labels.add(PQC)
    if special_situations(text):
        labels.add(SS)
    return labels
