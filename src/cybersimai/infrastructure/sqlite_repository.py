"""Persistencia auditable con SQLite, aislada del dominio."""

from contextlib import closing
from datetime import datetime
import json
from pathlib import Path
import sqlite3
from typing import Sequence
from uuid import UUID

from cybersimai.domain.models import Alert, EventType, SecurityEvent, Severity


class SqliteAuditRepository:
    def __init__(self, database_path: str) -> None:
        self._database_path = database_path

    def initialize(self) -> None:
        path = Path(self._database_path)
        if path.parent != Path("."):
            path.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._connect()) as connection:
            with connection:
                connection.executescript(
                    """
                    CREATE TABLE IF NOT EXISTS events (
                        event_id TEXT PRIMARY KEY,
                        occurred_at TEXT NOT NULL,
                        source_ip TEXT NOT NULL,
                        target TEXT NOT NULL,
                        event_type TEXT NOT NULL,
                        correlation_id TEXT NOT NULL,
                        attributes_json TEXT NOT NULL
                    );
                    CREATE TABLE IF NOT EXISTS alerts (
                        alert_id TEXT PRIMARY KEY,
                        created_at TEXT NOT NULL,
                        title TEXT NOT NULL,
                        description TEXT NOT NULL,
                        severity TEXT NOT NULL,
                        risk_score INTEGER NOT NULL,
                        correlation_id TEXT NOT NULL,
                        evidence_json TEXT NOT NULL,
                        detector_version TEXT NOT NULL
                    );
                    CREATE INDEX IF NOT EXISTS idx_alerts_created_at
                        ON alerts(created_at DESC);
                    CREATE INDEX IF NOT EXISTS idx_events_correlation
                        ON events(correlation_id);
                    CREATE TABLE IF NOT EXISTS audit_actions (
                        audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        occurred_at TEXT NOT NULL,
                        actor TEXT NOT NULL,
                        role TEXT NOT NULL,
                        action TEXT NOT NULL,
                        correlation_id TEXT NOT NULL
                    );
                    """
                )

    def save_run(
        self, events: Sequence[SecurityEvent], alerts: Sequence[Alert]
    ) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.executemany(
                    "INSERT INTO events VALUES (?, ?, ?, ?, ?, ?, ?)",
                    [
                        (
                            str(event.event_id),
                            event.occurred_at.isoformat(),
                            event.source_ip,
                            event.target,
                            event.event_type.value,
                            str(event.correlation_id),
                            json.dumps(dict(event.attributes), ensure_ascii=False),
                        )
                        for event in events
                    ],
                )
                connection.executemany(
                    "INSERT INTO alerts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    [
                        (
                            str(alert.alert_id),
                            alert.created_at.isoformat(),
                            alert.title,
                            alert.description,
                            alert.severity.value,
                            alert.risk_score,
                            str(alert.correlation_id),
                            json.dumps([str(item) for item in alert.evidence_event_ids]),
                            alert.detector_version,
                        )
                        for alert in alerts
                    ],
                )

    def list_alerts(self, limit: int = 100) -> Sequence[Alert]:
        safe_limit = max(1, min(limit, 1000))
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT alert_id, created_at, title, description, severity,
                       risk_score, correlation_id, evidence_json, detector_version
                FROM alerts ORDER BY created_at DESC LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return tuple(
            Alert(
                alert_id=UUID(row[0]),
                created_at=datetime.fromisoformat(row[1]),
                title=row[2],
                description=row[3],
                severity=Severity(row[4]),
                risk_score=row[5],
                correlation_id=UUID(row[6]),
                evidence_event_ids=tuple(UUID(item) for item in json.loads(row[7])),
                detector_version=row[8],
            )
            for row in rows
        )

    def list_events(self, limit: int = 100) -> Sequence[SecurityEvent]:
        safe_limit = max(1, min(limit, 1000))
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT event_id, occurred_at, source_ip, target, event_type,
                       correlation_id, attributes_json
                FROM events ORDER BY occurred_at DESC LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return tuple(
            SecurityEvent(
                event_id=UUID(row[0]),
                occurred_at=datetime.fromisoformat(row[1]),
                source_ip=row[2],
                target=row[3],
                event_type=EventType(row[4]),
                correlation_id=UUID(row[5]),
                attributes=json.loads(row[6]),
            )
            for row in rows
        )

    def counts(self) -> dict[str, int]:
        with closing(self._connect()) as connection:
            event_count = connection.execute("SELECT COUNT(*) FROM events").fetchone()[0]
            alert_count = connection.execute("SELECT COUNT(*) FROM alerts").fetchone()[0]
        return {"events": event_count, "alerts": alert_count}

    def record_action(
        self,
        actor: str,
        role: str,
        action: str,
        correlation_id: str,
    ) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO audit_actions
                        (occurred_at, actor, role, action, correlation_id)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        datetime.now().astimezone().isoformat(),
                        actor,
                        role,
                        action,
                        correlation_id,
                    ),
                )

    def list_audit_actions(self, limit: int = 100) -> tuple[dict[str, str], ...]:
        safe_limit = max(1, min(limit, 1000))
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT occurred_at, actor, role, action, correlation_id
                FROM audit_actions ORDER BY audit_id DESC LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return tuple(
            {
                "occurred_at": row[0],
                "actor": row[1],
                "role": row[2],
                "action": row[3],
                "correlation_id": row[4],
            }
            for row in rows
        )

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._database_path, timeout=10)
