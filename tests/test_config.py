import unittest

from cybersimai.config import Settings


class SettingsTests(unittest.TestCase):
    def test_loads_port_scan_threshold_from_environment(self) -> None:
        settings = Settings.from_environment(
            {"CYBERSIMAI_PORT_SCAN_THRESHOLD": "12"}
        )

        self.assertEqual(12, settings.port_scan_threshold)

    def test_rejects_port_scan_threshold_below_two(self) -> None:
        with self.assertRaisesRegex(ValueError, "port_scan_threshold"):
            Settings(port_scan_threshold=1)
