"""Autenticación por claves opacas sin almacenar secretos en claro."""

from dataclasses import dataclass
from hashlib import sha256
import hmac
from typing import Iterable

from cybersimai.domain.identity import Permission, Principal, Role


@dataclass(frozen=True, slots=True)
class ApiCredential:
    principal: Principal
    token: str

    def __post_init__(self) -> None:
        if len(self.token) < 24:
            raise ValueError("la clave API debe tener al menos 24 caracteres")


class ApiKeyAuthenticator:
    def __init__(self, credentials: Iterable[ApiCredential]) -> None:
        self._credentials = tuple(
            (sha256(item.token.encode("utf-8")).digest(), item.principal)
            for item in credentials
        )
        if not self._credentials:
            raise ValueError("se requiere al menos una credencial")

    def authenticate(self, token: str) -> Principal | None:
        candidate = sha256(token.encode("utf-8")).digest()
        for expected, principal in self._credentials:
            if hmac.compare_digest(candidate, expected):
                return principal
        return None


class AuthorizationPolicy:
    _permissions = {
        Role.ADMINISTRATOR: frozenset(Permission),
        Role.ANALYST: frozenset(
            (Permission.VIEW_SECURITY_DATA, Permission.RUN_SIMULATION)
        ),
        Role.AUDITOR: frozenset((Permission.VIEW_SECURITY_DATA,)),
    }

    def allows(self, principal: Principal, permission: Permission) -> bool:
        return permission in self._permissions[principal.role]
