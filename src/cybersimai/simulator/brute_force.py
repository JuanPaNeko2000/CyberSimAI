"""Escenario sintético de intentos fallidos de autenticación."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable, Sequence
from uuid import UUID, uuid4

from cybersimai.domain.models import EventType, SecurityEvent


@dataclass(frozen=True, slots=True)
class BruteForceScenario:
    source_ip: str = "198.51.100.25"
    target: str = "identity-service"
    attempts: int = 6
    interval_seconds: int = 5
    clock: Callable[[], datetime] = lambda: datetime.now(timezone.utc)
    id_factory: Callable[[], UUID] = uuid4

    def __post_init__(self) -> None:
        if self.attempts < 1:
            raise ValueError("attempts debe ser positivo")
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
                event_type=EventType.LOGIN_FAILURE,
                correlation_id=correlation_id,
                attributes={"scenario": "synthetic_brute_force", "attempt": str(index + 1)},
            )
            for index in range(self.attempts)
        )
