"""Interaction ingestion service (CSA-SW-01).

Normalises a transcript from a PSP / hub / medical-information channel into an Interaction
record and seals it with a SHA-256 hash of the original text (ALCOA+: original, accurate).
"""
import hashlib
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid

CHANNELS = {"phone", "chat", "email"}


class IntegrityError(Exception):
    """Raised when an interaction's text no longer matches the hash taken at ingestion."""


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class Interaction:
    text: str
    channel: str
    program_id: str
    interaction_at: datetime  # vendor clock, UTC: the moment the vendor received the information
    source_ref: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    hash: Optional[str] = None

    def verify(self) -> bool:
        if sha256(self.text) != self.hash:
            raise IntegrityError(f"interaction {self.id}: text does not match ingestion hash")
        return True


def ingest(text: str, channel: str, program_id: str, interaction_at: datetime, source_ref: str) -> Interaction:
    if channel not in CHANNELS:
        raise ValueError(f"unknown channel {channel!r}")
    if not text or not text.strip():
        raise ValueError("empty transcript")
    if interaction_at is None:
        raise ValueError("interaction date-time is mandatory (Day 0 source)")
    rec = Interaction(text=text, channel=channel, program_id=program_id,
                      interaction_at=interaction_at, source_ref=source_ref)
    rec.hash = sha256(text)
    return rec
