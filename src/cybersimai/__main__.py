"""Composition root para consola y dashboard local."""

import argparse
from datetime import timedelta
import os
import secrets

from cybersimai.application import RunAuditedSimulation, RunSimulation
from cybersimai.config import Settings
from cybersimai.detection import BruteForceDetector
from cybersimai.domain.identity import Principal, Role
from cybersimai.infrastructure import SqliteAuditRepository
from cybersimai.presentation import JsonAlertPresenter
from cybersimai.security import ApiCredential, ApiKeyAuthenticator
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
        token = os.environ.get("CYBERSIMAI_ADMIN_API_KEY") or secrets.token_urlsafe(32)
        generated = "CYBERSIMAI_ADMIN_API_KEY" not in os.environ
        authenticator = ApiKeyAuthenticator(
            (ApiCredential(Principal("local-admin", Role.ADMINISTRATOR), token),)
        )
        repository = SqliteAuditRepository(settings.database_path)
        repository.initialize()
        server = CyberSimServer(
            settings.host,
            settings.port,
            repository,
            lambda principal: RunAuditedSimulation(
                simulator=BruteForceScenario(
                    attempts=settings.failed_attempt_threshold + 1
                ),
                detector=detector,
                repository=repository,
                actor=principal.username,
                actor_role=principal.role.value,
            ),
            authenticator,
            settings.simulations_per_minute,
        )
        print(f"CyberSimAI disponible en http://{settings.host}:{settings.port}")
        if generated:
            print(f"Clave administrativa temporal: {token}")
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
