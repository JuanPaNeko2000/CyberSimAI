"""Actividad normal sintética para verificar falsos positivos."""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Sequence
from uuid import UUID, uuid4

from cybersimai.domain.models import EventType, SecurityEvent


@dataclass(frozen=True, slots=True)
class NormalLoginScenario:
    source_ip: str = "192.0.2.10"
    target: str = "identity-service"
    username: str = "synthetic-user"
    clock: Callable[[], datetime] = lambda: datetime.now(timezone.utc)
    id_factory: Callable[[], UUID] = uuid4

    def generate(self) -> Sequence[SecurityEvent]:
        correlation_id = self.id_factory()
        return (
            SecurityEvent(
                event_id=self.id_factory(),
                occurred_at=self.clock(),
                source_ip=self.source_ip,
                target=self.target,
                event_type=EventType.LOGIN_SUCCESS,
                correlation_id=correlation_id,
                attributes={
                    "scenario": "synthetic_normal_login",
                    "username": self.username,
                },
            ),
        )
