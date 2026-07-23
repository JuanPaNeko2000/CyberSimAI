"""Identidad y roles independientes del mecanismo de autenticación."""

from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    ADMINISTRATOR = "administrator"
    ANALYST = "analyst"
    AUDITOR = "auditor"


class Permission(StrEnum):
    VIEW_SECURITY_DATA = "view_security_data"
    RUN_SIMULATION = "run_simulation"


@dataclass(frozen=True, slots=True)
class Principal:
    username: str
    role: Role

    def __post_init__(self) -> None:
        if not self.username.strip():
            raise ValueError("username no puede estar vacío")
