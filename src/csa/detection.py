"""ICSR criteria detector (CSA-SW-03).

Detects the four minimum criteria of a valid ICSR (reporter, patient, suspect product,
adverse reaction) and returns the evidence span for each. Lexicons belong to the locked
model version held in the model registry (CSA-SW-08).
"""
import re
from dataclasses import dataclass
from typing import Dict, Optional

MODEL_VERSION = "csa-model 1.0.0"

PRODUCTS = ["velantra", "orvexa", "dulcimab", "renzapine"]

EVENT_TERMS = [
    "dizzy", "dizziness", "headache", "nausea", "vomiting", "rash", "hives", "itching", "swelling",
    "short of breath", "shortness of breath", "chest pain", "palpitations", "fainted", "passed out",
    "seizure", "fever", "diarrhea", "diarrhoea", "insomnia", "fatigue", "blurred vision", "bleeding",
    "bruising", "injection site reaction", "injection-site reaction", "hair loss", "anxiety",
    "hospitalized", "hospitalised", "rushed to the er", "emergency room", "allergic reaction",
]

REPORTER_CUES = [r"\bmy name is\b", r"\bthis is\b", r"\bi am calling\b", r"\bi'm calling\b",
                 r"\bi am the\b", r"\bi'm the\b", r"\bcalling about\b", r"\bcalling for\b"]

PATIENT_CUES = [r"\bi\b(?= (?:took|have|had|got|started|was|am|felt|feel|developed|noticed))",
                r"\bmy (?:mother|father|son|daughter|wife|husband|mom|dad|grandmother|grandfather|patient|child)\b",
                r"\bthe patient\b", r"\b\d{1,3}[- ]year[- ]old\b", r"\bmyself\b"]


@dataclass
class Span:
    start: int
    end: int
    text: str


def _first(rx_list, text) -> Optional[Span]:
    best = None
    for rx in rx_list:
        m = re.search(rx, text, re.I)
        if m and (best is None or m.start() < best.start):
            best = Span(m.start(), m.end(), text[m.start():m.end()])
    return best


def _first_term(terms, text) -> Optional[Span]:
    low = text.lower()
    best = None
    for t in terms:
        i = low.find(t)
        if i >= 0 and (best is None or i < best.start):
            best = Span(i, i + len(t), text[i:i + len(t)])
    return best


def detect(text: str) -> Dict[str, object]:
    criteria = {
        "reporter": _first(REPORTER_CUES, text),
        "patient": _first(PATIENT_CUES, text),
        "product": _first_term(PRODUCTS, text),
        "event": _first_term(EVENT_TERMS, text),
    }
    return {
        "criteria": criteria,
        "potentially_valid": all(criteria.values()),
        "model_version": MODEL_VERSION,
    }


def has_adverse_event(text: str) -> bool:
    return _first_term(EVENT_TERMS, text) is not None
