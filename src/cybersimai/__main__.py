"""Composition root para consola y dashboard local."""

import argparse
from datetime import timedelta

from cybersimai.application import RunAuditedSimulation, RunSimulation
from cybersimai.config import Settings
from cybersimai.detection import BruteForceDetector
from cybersimai.infrastructure import SqliteAuditRepository
from cybersimai.presentation import JsonAlertPresenter
from cybersimai.simulator import BruteForceScenario
from cybersimai.web import CyberSimServer


def main() -> None:
    parser = argparse.ArgumentParser(description="CyberSimAI")
    parser.add_argument(
        "command", choices=("simulate", "serve"), nargs="?", default="simulate"
    )
    arguments = parser.parse_args()
    settings = Settings.from_environment()
    detector = BruteForceDetector(
        threshold=settings.failed_attempt_threshold,
        window=timedelta(seconds=settings.window_seconds),
    )

    if arguments.command == "serve":
        repository = SqliteAuditRepository(settings.database_path)
        repository.initialize()
        server = CyberSimServer(
            settings.host,
            settings.port,
            repository,
            lambda: RunAuditedSimulation(
                simulator=BruteForceScenario(
                    attempts=settings.failed_attempt_threshold + 1
                ),
                detector=detector,
                repository=repository,
            ),
            settings.simulations_per_minute,
        )
        print(f"CyberSimAI disponible en http://{settings.host}:{settings.port}")
        server.serve_forever()
        return

    use_case = RunSimulation(
        simulator=BruteForceScenario(attempts=settings.failed_attempt_threshold + 1),
        detector=detector,
        presenter=JsonAlertPresenter(),
    )
    print(use_case.execute())


if __name__ == "__main__":
    main()
