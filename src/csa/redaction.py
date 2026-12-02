"""PHI redaction module (CSA-SW-02).

Replaces direct identifiers with typed tokens before any model processing and moves the
reporter's contact details into a restricted vault for follow-up (GVP VI personal data).
"""
import re
from dataclasses import dataclass, field
from typing import Dict

PATTERNS = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("PHONE", re.compile(r"\+?\d[\d\s().-]{7,}\d")),
    ("DOB", re.compile(r"\b(?:born on|date of birth is|dob is)\s+[\w\s,/-]+?\d{4}\b", re.I)),
    ("NAME", re.compile(r"\b(?:my name is|this is|i am|i'm)\s+([A-Z][a-z]+(?:\s[A-Z][a-z]+)?)")),
]


class AccessDenied(Exception):
    pass


@dataclass
class Vault:
    """Restricted store for reporter contact details, readable only by case processors."""
    _entries: Dict[str, Dict[str, str]] = field(default_factory=dict)

    def put(self, interaction_id: str, contact: Dict[str, str]) -> None:
        self._entries[interaction_id] = contact

    def read(self, interaction_id: str, role: str) -> Dict[str, str]:
        if role != "case_processor":
            raise AccessDenied(f"role {role!r} may not read reporter contact details")
        return self._entries.get(interaction_id, {})


def redact(text: str, interaction_id: str, vault: Vault) -> str:
    contact: Dict[str, str] = {}
    out = text
    for kind, rx in PATTERNS:
        def _sub(m, kind=kind):
            value = m.group(1) if (kind == "NAME" and m.groups()) else m.group(0)
            contact.setdefault(kind.lower(), value.strip())
            if kind == "NAME":
                return m.group(0).replace(m.group(1), "[NAME]")
            return f"[{kind}]"
        out = rx.sub(_sub, out)
    vault.put(interaction_id, contact)
    return out
