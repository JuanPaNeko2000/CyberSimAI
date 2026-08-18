from datetime import datetime, timedelta, timezone
import unittest
from uuid import UUID

from cybersimai.detection import PortScanDetector
from cybersimai.simulator import PortScanScenario


def scenario(ports: tuple[int, ...], interval: int = 2):
    ids = iter(UUID(int=value) for value in range(1, len(ports) + 2))
    return PortScanScenario(
        ports=ports,
        interval_seconds=interval,
        clock=lambda: datetime(2026, 1, 1, tzinfo=timezone.utc),
        id_factory=lambda: next(ids),
    ).generate()


class PortScanDetectorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.detector = PortScanDetector(8, timedelta(seconds=60))

    def test_alerts_on_unique_port_threshold(self) -> None:
        alerts = self.detector.detect(scenario((21, 22, 23, 25, 53, 80, 443, 445)))

        self.assertEqual(1, len(alerts))
        self.assertEqual("rules-port-scan/1.0", alerts[0].detector_version)
        self.assertEqual(8, len(alerts[0].evidence_event_ids))

    def test_repeated_port_does_not_increase_unique_count(self) -> None:
        events = scenario((22, 22, 22, 22, 22, 22, 22, 22))
        self.assertEqual((), self.detector.detect(events))

    def test_does_not_alert_outside_window(self) -> None:
        events = scenario((21, 22, 23, 25, 53, 80, 443, 445), interval=10)
        self.assertEqual((), self.detector.detect(events))

    def test_rejects_invalid_scenario_port(self) -> None:
        with self.assertRaises(ValueError):
            PortScanScenario(ports=(0,))
