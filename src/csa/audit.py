"""Audit trail and model registry (CSA-SW-08).

AuditTrail: append-only, hash-chained log (21 CFR 11.10(e)). Each entry hashes the previous one,
so any edit or deletion breaks verify_chain().
ModelRegistry: holds the locked, validated model version and refuses any other version.
"""
import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional


class ChainBroken(Exception):
    pass


class UnvalidatedModel(Exception):
    pass


@dataclass
class AuditTrail:
    entries: List[Dict[str, object]] = field(default_factory=list)

    def record(self, user: str, action: str, old, new, model_version: str, reason: Optional[str] = None) -> Dict:
        prev = self.entries[-1]["hash"] if self.entries else "GENESIS"
        entry = {
            "seq": len(self.entries) + 1,
            "ts": datetime.now(timezone.utc).isoformat(),
            "user": user, "action": action, "old": old, "new": new,
            "reason": reason, "model_version": model_version, "prev_hash": prev,
        }
        entry["hash"] = hashlib.sha256(json.dumps(entry, sort_keys=True, default=str).encode()).hexdigest()
        self.entries.append(entry)
        return entry

    def verify_chain(self) -> bool:
        prev = "GENESIS"
        for e in self.entries:
            body = {k: v for k, v in e.items() if k != "hash"}
            if e["prev_hash"] != prev:
                raise ChainBroken(f"entry {e['seq']} does not follow its predecessor")
            if hashlib.sha256(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest() != e["hash"]:
                raise ChainBroken(f"entry {e['seq']} was modified")
            prev = e["hash"]
        return True


@dataclass
class ModelRecord:
    version: str
    locked: bool
    sensitivity: float
    specificity: float
    validation_set: str


class ModelRegistry:
    MIN_SENSITIVITY = 0.95

    def __init__(self):
        self._models: Dict[str, ModelRecord] = {}

    def register(self, rec: ModelRecord) -> None:
        self._models[rec.version] = rec

    def lock(self, version: str) -> None:
        rec = self._models[version]
        if rec.sensitivity < self.MIN_SENSITIVITY:
            raise UnvalidatedModel(f"{version}: sensitivity {rec.sensitivity:.3f} below {self.MIN_SENSITIVITY}")
        rec.locked = True

    def require_locked(self, version: str) -> ModelRecord:
        rec = self._models.get(version)
        if rec is None or not rec.locked:
            raise UnvalidatedModel(f"model version {version!r} is not locked in the registry; processing refused")
        return rec
