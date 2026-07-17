"""Detector explicable de fuerza bruta basado en ventana temporal."""

from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import timedelta, timezone
from typing import Iterable, Sequence
from uuid import uuid4

from cybersimai.domain.models import Alert, EventType, SecurityEvent, Severity


@dataclass(frozen=True, slots=True)
class BruteForceDetector:
    threshold: int
    window: timedelta
    version: str = "rules-brute-force/1.0"

    def __post_init__(self) -> None:
        if self.threshold < 2:
            raise ValueError("threshold debe ser al menos 2")
        if self.window.total_seconds() <= 0:
            raise ValueError("window debe ser positiva")

    def detect(self, events: Iterable[SecurityEvent]) -> Sequence[Alert]:
        windows: dict[tuple[str, str], deque[SecurityEvent]] = defaultdict(deque)
        alerts: list[Alert] = []
        alerted: set[tuple[str, str]] = set()

        for event in sorted(events, key=lambda item: item.occurred_at):
            if event.event_type is not EventType.LOGIN_FAILURE:
                continue
            key = (event.source_ip, event.target)
            current = windows[key]
            boundary = event.occurred_at - self.window
            while current and current[0].occurred_at < boundary:
                current.popleft()
            current.append(event)

            if len(current) >= self.threshold and key not in alerted:
                evidence = tuple(item.event_id for item in current)
                alerts.append(
                    Alert(
                        alert_id=uuid4(),
                        created_at=event.occurred_at.astimezone(timezone.utc),
                        title="Posible ataque de fuerza bruta",
                        description=(
                            f"{len(current)} intentos fallidos desde {event.source_ip} "
                            f"contra {event.target} en {int(self.window.total_seconds())} segundos."
                        ),
                        severity=Severity.HIGH,
                        risk_score=min(100, 60 + len(current) * 5),
                        correlation_id=event.correlation_id,
                        evidence_event_ids=evidence,
                        detector_version=self.version,
                    )
                )
                alerted.add(key)

        return tuple(alerts)
