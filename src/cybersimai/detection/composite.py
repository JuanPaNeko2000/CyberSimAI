"""Ejecución de múltiples detectores mediante el mismo contrato."""

from dataclasses import dataclass
from typing import Iterable, Sequence

from cybersimai.domain.models import Alert, SecurityEvent
from cybersimai.domain.ports import ThreatDetector


@dataclass(frozen=True, slots=True)
class CompositeDetector:
    detectors: tuple[ThreatDetector, ...]

    def __post_init__(self) -> None:
        if not self.detectors:
            raise ValueError("se requiere al menos un detector")

    def detect(self, events: Iterable[SecurityEvent]) -> Sequence[Alert]:
        materialized = tuple(events)
        alerts = (
            alert
            for detector in self.detectors
            for alert in detector.detect(materialized)
        )
        return tuple(sorted(alerts, key=lambda alert: alert.created_at))
