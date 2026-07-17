"""Presentación JSON desacoplada del dominio."""

import json
from typing import Sequence

from cybersimai.domain.models import Alert, SecurityEvent


class JsonAlertPresenter:
    def present(self, alerts: Sequence[Alert]) -> str:
        records = [
            {
                "alert_id": str(alert.alert_id),
                "created_at": alert.created_at.isoformat(),
                "title": alert.title,
                "description": alert.description,
                "severity": alert.severity.value,
                "risk_score": alert.risk_score,
                "correlation_id": str(alert.correlation_id),
                "evidence_event_ids": [
                    str(event_id) for event_id in alert.evidence_event_ids
                ],
                "detector_version": alert.detector_version,
            }
            for alert in alerts
        ]
        return json.dumps(records, ensure_ascii=False, indent=2)


class JsonEventPresenter:
    def present(self, events: Sequence[SecurityEvent]) -> str:
        records = [
            {
                "event_id": str(event.event_id),
                "occurred_at": event.occurred_at.isoformat(),
                "source_ip": event.source_ip,
                "target": event.target,
                "event_type": event.event_type.value,
                "correlation_id": str(event.correlation_id),
                "attributes": dict(event.attributes),
            }
            for event in events
        ]
        return json.dumps(records, ensure_ascii=False, indent=2)
