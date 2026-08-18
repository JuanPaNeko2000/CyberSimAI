"""Modelos inmutables del dominio."""

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from ipaddress import ip_address
from types import MappingProxyType
from typing import Mapping
from uuid import UUID


class EventType(StrEnum):
    LOGIN_SUCCESS = "login_success"
    LOGIN_FAILURE = "login_failure"
    CONNECTION_ATTEMPT = "connection_attempt"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True, slots=True)
class SecurityEvent:
    event_id: UUID
    occurred_at: datetime
    source_ip: str
    target: str
    event_type: EventType
    correlation_id: UUID
    attributes: Mapping[str, str]

    def __post_init__(self) -> None:
        if self.occurred_at.tzinfo is None:
            raise ValueError("occurred_at debe incluir zona horaria")
        if not self.target.strip():
            raise ValueError("target no puede estar vacío")
        ip_address(self.source_ip)
        object.__setattr__(self, "occurred_at", self.occurred_at.astimezone(timezone.utc))
        object.__setattr__(self, "attributes", MappingProxyType(dict(self.attributes)))


@dataclass(frozen=True, slots=True)
class Alert:
    alert_id: UUID
    created_at: datetime
    title: str
    description: str
    severity: Severity
    risk_score: int
    correlation_id: UUID
    evidence_event_ids: tuple[UUID, ...]
    detector_version: str

    def __post_init__(self) -> None:
        if not 0 <= self.risk_score <= 100:
            raise ValueError("risk_score debe estar entre 0 y 100")
        if not self.evidence_event_ids:
            raise ValueError("una alerta debe incluir evidencia")
