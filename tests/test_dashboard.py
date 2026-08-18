import unittest

from cybersimai.web.dashboard import DASHBOARD_HTML
from cybersimai.web.dashboard_assets import DASHBOARD_CSS, DASHBOARD_JS


class SecurityOperationsDashboardTests(unittest.TestCase):
    def test_loads_local_assets_without_inline_code(self) -> None:
        self.assertIn('href="/assets/dashboard.css"', DASHBOARD_HTML)
        self.assertIn('src="/assets/dashboard.js"', DASHBOARD_HTML)
        self.assertNotIn("<style", DASHBOARD_HTML)
        self.assertNotIn("<script>", DASHBOARD_HTML)

    def test_exposes_accessible_operations_controls(self) -> None:
        self.assertIn('aria-label="Navegación principal"', DASHBOARD_HTML)
        self.assertIn('role="status"', DASHBOARD_HTML)
        self.assertIn('aria-labelledby="drawer-title"', DASHBOARD_HTML)
        self.assertIn('id="severity-filter"', DASHBOARD_HTML)

    def test_renders_api_values_without_inner_html(self) -> None:
        self.assertIn("textContent", DASHBOARD_JS)
        self.assertIn("replaceChildren", DASHBOARD_JS)
        self.assertNotIn("innerHTML", DASHBOARD_JS)
        self.assertNotIn(".style", DASHBOARD_JS)

    def test_assets_are_self_contained(self) -> None:
        self.assertNotIn("https://", DASHBOARD_HTML + DASHBOARD_CSS + DASHBOARD_JS)
        self.assertIn("@media(max-width:760px)", DASHBOARD_CSS)


if __name__ == "__main__":
    unittest.main()
