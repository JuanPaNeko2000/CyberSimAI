from datetime import datetime, timedelta, timezone
import unittest
from uuid import UUID

from cybersimai.detection import BruteForceDetector
from cybersimai.simulator import BruteForceScenario


def scenario(attempts: int, interval: int = 5):
    ids = iter(UUID(int=value) for value in range(1, attempts + 2))
    return BruteForceScenario(
        attempts=attempts,
        interval_seconds=interval,
        clock=lambda: datetime(2026, 1, 1, tzinfo=timezone.utc),
        id_factory=lambda: next(ids),
    ).generate()


class BruteForceDetectorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.detector = BruteForceDetector(threshold=5, window=timedelta(seconds=60))

    def test_alerts_when_threshold_is_reached(self) -> None:
        alerts = self.detector.detect(scenario(5))

        self.assertEqual(1, len(alerts))
        self.assertEqual(5, len(alerts[0].evidence_event_ids))
        self.assertEqual("rules-brute-force/1.0", alerts[0].detector_version)

    def test_does_not_alert_below_threshold(self) -> None:
        self.assertEqual((), self.detector.detect(scenario(4)))

    def test_does_not_alert_outside_time_window(self) -> None:
        self.assertEqual((), self.detector.detect(scenario(5, interval=20)))
