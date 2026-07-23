import unittest

from cybersimai.application import RunAuditedSimulation, RunSimulation


class StubSimulator:
    def generate(self):
        return ("event",)


class StubDetector:
    def detect(self, events):
        return ("alert",) if events == ("event",) else ()


class StubPresenter:
    def present(self, alerts):
        return "presented" if alerts == ("alert",) else "empty"


class StubRepository:
    def __init__(self):
        self.saved = None

    def save_run(self, events, alerts):
        self.saved = (events, alerts)

    def list_alerts(self, limit=100):
        return ()

    def list_events(self, limit=100):
        return ()

    def record_action(self, actor, role, action, correlation_id):
        self.action = (actor, role, action, correlation_id)


class RunSimulationTests(unittest.TestCase):
    def test_orchestrates_collaborators(self) -> None:
        use_case = RunSimulation(StubSimulator(), StubDetector(), StubPresenter())
        self.assertEqual("presented", use_case.execute())

    def test_audited_run_persists_events_and_alerts(self) -> None:
        repository = StubRepository()
        use_case = RunAuditedSimulation(
            StubSimulator(), StubDetector(), repository
        )

        alerts = use_case.execute()

        self.assertEqual(("alert",), alerts)
        self.assertEqual((("event",), ("alert",)), repository.saved)
        self.assertEqual("simulation.executed", repository.action[2])
