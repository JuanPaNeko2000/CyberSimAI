"""Interfaces que invierten dependencias entre capas."""

from typing import Iterable, Protocol, Sequence

from .models import Alert, SecurityEvent


class EventSimulator(Protocol):
    def generate(self) -> Sequence[SecurityEvent]:
        """Genera eventos sin interactuar con sistemas reales."""


class ThreatDetector(Protocol):
    def detect(self, events: Iterable[SecurityEvent]) -> Sequence[Alert]:
        """Analiza eventos y devuelve alertas explicables."""


class AlertPresenter(Protocol):
    def present(self, alerts: Sequence[Alert]) -> str:
        """Convierte alertas en una representación de salida."""


class AuditRepository(Protocol):
    def save_run(
        self, events: Sequence[SecurityEvent], alerts: Sequence[Alert]
    ) -> None:
        """Conserva una ejecución y su evidencia."""

    def list_alerts(self, limit: int = 100) -> Sequence[Alert]:
        """Devuelve las alertas recientes."""

    def list_events(self, limit: int = 100) -> Sequence[SecurityEvent]:
        """Devuelve los eventos recientes para análisis y aprendizaje."""

    def record_action(
        self,
        actor: str,
        role: str,
        action: str,
        correlation_id: str,
    ) -> None:
        """Registra quién realizó una acción sensible."""
