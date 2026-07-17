import unittest

from cybersimai.security import FixedWindowRateLimiter


class FixedWindowRateLimiterTests(unittest.TestCase):
    def test_blocks_requests_over_limit(self) -> None:
        limiter = FixedWindowRateLimiter(limit=2, clock=lambda: 10.0)

        self.assertTrue(limiter.allow("client"))
        self.assertTrue(limiter.allow("client"))
        self.assertFalse(limiter.allow("client"))

    def test_releases_capacity_after_window(self) -> None:
        time = iter((0.0, 1.0, 61.0))
        limiter = FixedWindowRateLimiter(
            limit=2, window_seconds=60, clock=lambda: next(time)
        )

        self.assertTrue(limiter.allow("client"))
        self.assertTrue(limiter.allow("client"))
        self.assertTrue(limiter.allow("client"))

    def test_separates_clients(self) -> None:
        limiter = FixedWindowRateLimiter(limit=1, clock=lambda: 1.0)

        self.assertTrue(limiter.allow("client-a"))
        self.assertTrue(limiter.allow("client-b"))
