from datetime import datetime
import unittest
from uuid import uuid4

from cybersimai.domain.models import EventType, SecurityEvent


class SecurityEventTests(unittest.TestCase):
    def test_rejects_datetime_without_timezone(self) -> None:
        with self.assertRaisesRegex(ValueError, "zona horaria"):
            SecurityEvent(
                event_id=uuid4(),
                occurred_at=datetime(2026, 1, 1),
                source_ip="192.0.2.1",
                target="identity",
                event_type=EventType.LOGIN_FAILURE,
                correlation_id=uuid4(),
                attributes={},
            )

    def test_rejects_invalid_ip(self) -> None:
        with self.assertRaises(ValueError):
            SecurityEvent(
                event_id=uuid4(),
                occurred_at=datetime.now().astimezone(),
                source_ip="not-an-ip",
                target="identity",
                event_type=EventType.LOGIN_FAILURE,
                correlation_id=uuid4(),
                attributes={},
            )
