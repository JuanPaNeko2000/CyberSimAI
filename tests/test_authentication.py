import unittest

from cybersimai.domain.identity import Permission, Principal, Role
from cybersimai.security import ApiCredential, ApiKeyAuthenticator, AuthorizationPolicy


TOKEN = "test-token-with-at-least-24-characters"


class ApiKeyAuthenticatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.principal = Principal("analyst-one", Role.ANALYST)
        self.authenticator = ApiKeyAuthenticator(
            (ApiCredential(self.principal, TOKEN),)
        )

    def test_authenticates_valid_key(self) -> None:
        self.assertEqual(self.principal, self.authenticator.authenticate(TOKEN))

    def test_rejects_invalid_key(self) -> None:
        self.assertIsNone(self.authenticator.authenticate("incorrect"))

    def test_rejects_short_keys(self) -> None:
        with self.assertRaises(ValueError):
            ApiCredential(self.principal, "short")


class AuthorizationPolicyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = AuthorizationPolicy()

    def test_analyst_can_run_simulation(self) -> None:
        principal = Principal("analyst", Role.ANALYST)
        self.assertTrue(self.policy.allows(principal, Permission.RUN_SIMULATION))

    def test_auditor_can_view_but_cannot_run(self) -> None:
        principal = Principal("auditor", Role.AUDITOR)
        self.assertTrue(
            self.policy.allows(principal, Permission.VIEW_SECURITY_DATA)
        )
        self.assertFalse(self.policy.allows(principal, Permission.RUN_SIMULATION))
