"""Review queue and e-signature service (CSA-SW-07).

Every detection goes to the human case-processor queue. Export requires an electronic
signature (user, UTC time, meaning). Overrides require a reason. There is no code path that
submits a case without a signed human review.
"""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional

from .audit import AuditTrail

MEANINGS = {"CONFIRMED": "Confirmed as valid ICSR", "REJECTED": "Rejected - not a case"}


class SignatureRequired(Exception):
    pass


class ReasonRequired(Exception):
    pass


@dataclass
class Signature:
    user: str
    signed_at: datetime
    meaning: str


@dataclass
class Case:
    id: str
    proposal: Dict[str, str]
    model_version: str
    signature: Optional[Signature] = None
    overrides: List[Dict[str, str]] = field(default_factory=list)


class ReviewQueue:
    def __init__(self, audit: AuditTrail):
        self.audit = audit
        self.cases: Dict[str, Case] = {}

    def enqueue(self, case: Case) -> None:
        self.cases[case.id] = case
        self.audit.record("system", "enqueue", None, case.id, case.model_version)

    def pending(self) -> List[Case]:
        return [c for c in self.cases.values() if c.signature is None]

    def override(self, case_id: str, user: str, field_name: str, new_value: str, reason: str) -> None:
        if not reason or not reason.strip():
            raise ReasonRequired("an override requires a reason")
        case = self.cases[case_id]
        old = case.proposal.get(field_name)
        case.proposal[field_name] = new_value
        case.overrides.append({"field": field_name, "old": old, "new": new_value, "reason": reason, "user": user})
        self.audit.record(user, f"override:{field_name}", old, new_value, case.model_version, reason=reason)

    def sign(self, case_id: str, user: str, password_ok: bool, meaning: str) -> Signature:
        if not password_ok:
            raise SignatureRequired("re-authentication failed; signature not applied")
        if meaning not in MEANINGS:
            raise ValueError(f"unknown signature meaning {meaning!r}")
        case = self.cases[case_id]
        case.signature = Signature(user, datetime.now(timezone.utc), MEANINGS[meaning])
        self.audit.record(user, "sign", None, MEANINGS[meaning], case.model_version)
        return case.signature

    def export(self, case_id: str) -> Dict[str, object]:
        case = self.cases[case_id]
        if case.signature is None:
            raise SignatureRequired(f"case {case_id} has no electronic signature; export refused")
        if case.signature.meaning != MEANINGS["CONFIRMED"]:
            raise SignatureRequired(f"case {case_id} was rejected by the reviewer; nothing to export")
        self.audit.record(case.signature.user, "export", None, case_id, case.model_version)
        return {"case": case.proposal, "signature": case.signature.__dict__, "model_version": case.model_version}
