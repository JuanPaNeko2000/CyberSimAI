"""Escenario sintético de conexiones a múltiples puertos."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable, Sequence
from uuid import UUID, uuid4

from cybersimai.domain.models import EventType, SecurityEvent


@dataclass(frozen=True, slots=True)
class PortScanScenario:
    source_ip: str = "203.0.113.42"
    target: str = "network-gateway"
    ports: tuple[int, ...] = (21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3389)
    interval_seconds: int = 2
    clock: Callable[[], datetime] = lambda: datetime.now(timezone.utc)
    id_factory: Callable[[], UUID] = uuid4

    def __post_init__(self) -> None:
        if not self.ports:
            raise ValueError("ports no puede estar vacío")
        if any(not 1 <= port <= 65535 for port in self.ports):
            raise ValueError("cada puerto debe estar entre 1 y 65535")
        if self.interval_seconds < 0:
            raise ValueError("interval_seconds no puede ser negativo")

    def generate(self) -> Sequence[SecurityEvent]:
        start = self.clock()
        correlation_id = self.id_factory()
        return tuple(
            SecurityEvent(
                event_id=self.id_factory(),
                occurred_at=start + timedelta(seconds=index * self.interval_seconds),
                source_ip=self.source_ip,
                target=self.target,
                event_type=EventType.CONNECTION_ATTEMPT,
                correlation_id=correlation_id,
                attributes={
                    "scenario": "synthetic_port_scan",
                    "port": str(port),
                },
            )
            for index, port in enumerate(self.ports)
        )
