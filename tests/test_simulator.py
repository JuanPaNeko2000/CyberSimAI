from datetime import datetime, timezone
import unittest
from uuid import UUID

from cybersimai.domain.models import EventType
from cybersimai.simulator import BruteForceScenario


class BruteForceScenarioTests(unittest.TestCase):
    def test_generates_expected_synthetic_events(self) -> None:
        ids = iter(UUID(int=value) for value in range(1, 6))
        scenario = BruteForceScenario(
            attempts=3,
            interval_seconds=5,
            clock=lambda: datetime(2026, 1, 1, tzinfo=timezone.utc),
            id_factory=lambda: next(ids),
        )

        events = scenario.generate()

        self.assertEqual(3, len(events))
        self.assertTrue(all(e.event_type is EventType.LOGIN_FAILURE for e in events))
        self.assertTrue(all(e.attributes["scenario"] == "synthetic_brute_force" for e in events))
        self.assertEqual(events[0].correlation_id, events[-1].correlation_id)
        self.assertEqual(10, (events[-1].occurred_at - events[0].occurred_at).seconds)
