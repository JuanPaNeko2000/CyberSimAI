"""Caso de uso que orquesta abstracciones, no implementaciones."""

from dataclasses import dataclass

from cybersimai.domain.models import Alert
from cybersimai.domain.ports import (
    AlertPresenter,
    AuditRepository,
    EventSimulator,
    ThreatDetector,
)


@dataclass(slots=True)
class RunSimulation:
    simulator: EventSimulator
    detector: ThreatDetector
    presenter: AlertPresenter

    def execute(self) -> str:
        events = self.simulator.generate()
        alerts = self.detector.detect(events)
        return self.presenter.present(alerts)


@dataclass(slots=True)
class RunAuditedSimulation:
    simulator: EventSimulator
    detector: ThreatDetector
    repository: AuditRepository

    def execute(self) -> tuple[Alert, ...]:
        events = tuple(self.simulator.generate())
        alerts = tuple(self.detector.detect(events))
        self.repository.save_run(events, alerts)
        return alerts
