"""Configuración validada y cargada desde el entorno."""

from dataclasses import dataclass
import os
from typing import Mapping


@dataclass(frozen=True, slots=True)
class Settings:
    failed_attempt_threshold: int = 5
    window_seconds: int = 60
    database_path: str = "data/cybersimai.db"
    host: str = "127.0.0.1"
    port: int = 8080
    simulations_per_minute: int = 10
    port_scan_threshold: int = 8

    def __post_init__(self) -> None:
        if self.failed_attempt_threshold < 2:
            raise ValueError("failed_attempt_threshold debe ser al menos 2")
        if self.window_seconds < 1:
            raise ValueError("window_seconds debe ser positivo")
        if not self.database_path.strip():
            raise ValueError("database_path no puede estar vacío")
        if not 1 <= self.port <= 65535:
            raise ValueError("port debe estar entre 1 y 65535")
        if self.simulations_per_minute < 1:
            raise ValueError("simulations_per_minute debe ser positivo")
        if self.port_scan_threshold < 2:
            raise ValueError("port_scan_threshold debe ser al menos 2")

    @classmethod
    def from_environment(cls, environment: Mapping[str, str] | None = None) -> "Settings":
        values = os.environ if environment is None else environment
        return cls(
            failed_attempt_threshold=int(
                values.get("CYBERSIMAI_FAILED_ATTEMPT_THRESHOLD", "5")
            ),
            window_seconds=int(values.get("CYBERSIMAI_WINDOW_SECONDS", "60")),
            database_path=values.get(
                "CYBERSIMAI_DATABASE_PATH", "data/cybersimai.db"
            ),
            host=values.get("CYBERSIMAI_HOST", "127.0.0.1"),
            port=int(values.get("CYBERSIMAI_PORT", "8080")),
            simulations_per_minute=int(
                values.get("CYBERSIMAI_SIMULATIONS_PER_MINUTE", "10")
            ),
            port_scan_threshold=int(
                values.get("CYBERSIMAI_PORT_SCAN_THRESHOLD", "8")
            ),
        )
