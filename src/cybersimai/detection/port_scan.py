"""Detector explicable de conexiones a múltiples puertos."""

from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import timedelta, timezone
from typing import Iterable, Sequence
from uuid import uuid4

from cybersimai.domain.models import Alert, EventType, SecurityEvent, Severity


@dataclass(frozen=True, slots=True)
class PortScanDetector:
    unique_port_threshold: int
    window: timedelta
    version: str = "rules-port-scan/1.0"

    def __post_init__(self) -> None:
        if self.unique_port_threshold < 2:
            raise ValueError("unique_port_threshold debe ser al menos 2")
        if self.window.total_seconds() <= 0:
            raise ValueError("window debe ser positiva")

    def detect(self, events: Iterable[SecurityEvent]) -> Sequence[Alert]:
        windows: dict[tuple[str, str], deque[SecurityEvent]] = defaultdict(deque)
        alerts: list[Alert] = []
        alerted: set[tuple[str, str]] = set()

        for event in sorted(events, key=lambda item: item.occurred_at):
            if event.event_type is not EventType.CONNECTION_ATTEMPT:
                continue
            try:
                port = int(event.attributes["port"])
            except (KeyError, TypeError, ValueError):
                continue
            if not 1 <= port <= 65535:
                continue

            key = (event.source_ip, event.target)
            current = windows[key]
            boundary = event.occurred_at - self.window
            while current and current[0].occurred_at < boundary:
                current.popleft()
            current.append(event)
            unique_ports = {int(item.attributes["port"]) for item in current}

            if len(unique_ports) >= self.unique_port_threshold and key not in alerted:
                alerts.append(
                    Alert(
                        alert_id=uuid4(),
                        created_at=event.occurred_at.astimezone(timezone.utc),
                        title="Posible escaneo de puertos",
                        description=(
                            f"{len(unique_ports)} puertos distintos desde {event.source_ip} "
                            f"contra {event.target} en {int(self.window.total_seconds())} segundos."
                        ),
                        severity=Severity.MEDIUM,
                        risk_score=min(100, 45 + len(unique_ports) * 4),
                        correlation_id=event.correlation_id,
                        evidence_event_ids=tuple(item.event_id for item in current),
                        detector_version=self.version,
                    )
                )
                alerted.add(key)

        return tuple(alerts)
