from datetime import datetime, timedelta, timezone
import unittest

from cybersimai.detection import BruteForceDetector, CompositeDetector, PortScanDetector
from cybersimai.simulator import (
    BruteForceScenario,
    NormalLoginScenario,
    PortScanScenario,
    ScenarioSuite,
)


class DetectionCompositionTests(unittest.TestCase):
    def test_suite_produces_two_alerts_and_ignores_normal_activity(self) -> None:
        fixed_clock = lambda: datetime(2026, 1, 1, tzinfo=timezone.utc)
        simulator = ScenarioSuite(
            (
                NormalLoginScenario(clock=fixed_clock),
                BruteForceScenario(attempts=5, clock=fixed_clock),
                PortScanScenario(ports=(21, 22, 23, 25), clock=fixed_clock),
            )
        )
        detector = CompositeDetector(
            (
                BruteForceDetector(5, timedelta(seconds=60)),
                PortScanDetector(4, timedelta(seconds=60)),
            )
        )

        alerts = detector.detect(simulator.generate())

        self.assertEqual(2, len(alerts))
        self.assertEqual(
            {"rules-brute-force/1.0", "rules-port-scan/1.0"},
            {alert.detector_version for alert in alerts},
        )
