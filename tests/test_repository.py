from datetime import datetime, timezone
from pathlib import Path
import tempfile
import unittest
from uuid import uuid4

from cybersimai.domain.models import Alert, EventType, SecurityEvent, Severity
from cybersimai.infrastructure import SqliteAuditRepository


class SqliteAuditRepositoryTests(unittest.TestCase):
    def test_saves_and_reads_auditable_run(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repository = SqliteAuditRepository(str(Path(directory) / "audit.db"))
            repository.initialize()
            correlation_id = uuid4()
            event = SecurityEvent(
                uuid4(),
                datetime.now(timezone.utc),
                "192.0.2.5",
                "identity",
                EventType.LOGIN_FAILURE,
                correlation_id,
                {"scenario": "test"},
            )
            alert = Alert(
                uuid4(),
                datetime.now(timezone.utc),
                "Test alert",
                "Test description",
                Severity.HIGH,
                80,
                correlation_id,
                (event.event_id,),
                "test/1.0",
            )

            repository.save_run((event,), (alert,))

            self.assertEqual({"events": 1, "alerts": 1}, repository.counts())
            self.assertEqual(alert, repository.list_alerts()[0])
            self.assertEqual(event, repository.list_events()[0])
            repository.record_action(
                "analyst-one", "analyst", "simulation.executed", str(correlation_id)
            )
            audit = repository.list_audit_actions()
            self.assertEqual("analyst-one", audit[0]["actor"])
            self.assertEqual("simulation.executed", audit[0]["action"])
