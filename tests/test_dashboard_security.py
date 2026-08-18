import unittest

from cybersimai.web.dashboard import DASHBOARD_HTML
from cybersimai.web.dashboard_assets import DASHBOARD_JS


class DashboardSecurityTests(unittest.TestCase):
    def test_uses_external_script_and_stylesheet(self) -> None:
        self.assertIn('src="/assets/dashboard.js"', DASHBOARD_HTML)
        self.assertIn('href="/assets/dashboard.css"', DASHBOARD_HTML)
        self.assertNotIn("<style", DASHBOARD_HTML)
        self.assertNotIn("style=", DASHBOARD_HTML)

    def test_renders_api_values_as_text_not_html(self) -> None:
        self.assertIn("textContent", DASHBOARD_JS)
        self.assertNotIn("innerHTML", DASHBOARD_JS)
