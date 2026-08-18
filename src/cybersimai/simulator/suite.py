"""Composición de escenarios sin conocer sus implementaciones."""

from dataclasses import dataclass
from typing import Sequence

from cybersimai.domain.models import SecurityEvent
from cybersimai.domain.ports import EventSimulator


@dataclass(frozen=True, slots=True)
class ScenarioSuite:
    scenarios: tuple[EventSimulator, ...]

    def __post_init__(self) -> None:
        if not self.scenarios:
            raise ValueError("se requiere al menos un escenario")

    def generate(self) -> Sequence[SecurityEvent]:
        return tuple(
            event
            for scenario in self.scenarios
            for event in scenario.generate()
        )
