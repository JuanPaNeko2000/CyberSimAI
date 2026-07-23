"""Entidades y contratos del dominio."""

from .models import Alert, EventType, SecurityEvent, Severity
from .identity import Permission, Principal, Role

__all__ = [
    "Alert",
    "EventType",
    "Permission",
    "Principal",
    "Role",
    "SecurityEvent",
    "Severity",
]
