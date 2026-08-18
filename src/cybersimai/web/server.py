"""Servidor HTTP local y adaptador de API."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from typing import Callable
from urllib.parse import urlsplit

from cybersimai.application import RunAuditedSimulation
from cybersimai.domain.identity import Permission, Principal
from cybersimai.infrastructure import SqliteAuditRepository
from cybersimai.presentation import JsonAlertPresenter, JsonEventPresenter
from cybersimai.security import (
    ApiKeyAuthenticator,
    AuthorizationPolicy,
    FixedWindowRateLimiter,
)
from cybersimai.web.dashboard import DASHBOARD_HTML
from cybersimai.web.dashboard_assets import DASHBOARD_CSS, DASHBOARD_JS


class CyberSimServer:
    def __init__(
        self,
        host: str,
        port: int,
        repository: SqliteAuditRepository,
        use_case_factory: Callable[[Principal], RunAuditedSimulation],
        authenticator: ApiKeyAuthenticator,
        simulations_per_minute: int = 10,
    ) -> None:
        self._host = host
        self._port = port
        self._repository = repository
        self._use_case_factory = use_case_factory
        self._authenticator = authenticator
        self._simulations_per_minute = simulations_per_minute

    def serve_forever(self) -> None:
        repository = self._repository
        use_case_factory = self._use_case_factory
        limiter = FixedWindowRateLimiter(self._simulations_per_minute)
        authenticator = self._authenticator
        authorization = AuthorizationPolicy()

        class RequestHandler(BaseHTTPRequestHandler):
            server_version = "CyberSimAI"
            sys_version = ""

            def do_GET(self) -> None:
                path = urlsplit(self.path).path
                if path == "/":
                    self._send(DASHBOARD_HTML, "text/html; charset=utf-8")
                elif path == "/assets/dashboard.css":
                    self._send(DASHBOARD_CSS, "text/css; charset=utf-8")
                elif path == "/assets/dashboard.js":
                    self._send(DASHBOARD_JS, "text/javascript; charset=utf-8")
                elif path == "/health":
                    self._json({"status": "ok"})
                elif path == "/api/summary":
                    if not self._require(Permission.VIEW_SECURITY_DATA):
                        return
                    self._json(repository.counts())
                elif path == "/api/alerts":
                    if not self._require(Permission.VIEW_SECURITY_DATA):
                        return
                    payload = JsonAlertPresenter().present(repository.list_alerts())
                    self._send(payload, "application/json")
                elif path == "/api/events":
                    if not self._require(Permission.VIEW_SECURITY_DATA):
                        return
                    payload = JsonEventPresenter().present(repository.list_events())
                    self._send(payload, "application/json")
                elif path == "/api/audit":
                    if not self._require(Permission.VIEW_SECURITY_DATA):
                        return
                    self._json(repository.list_audit_actions())
                else:
                    self._json({"error": "not_found"}, HTTPStatus.NOT_FOUND)

            def do_POST(self) -> None:
                path = urlsplit(self.path).path
                if path != "/api/simulations":
                    self._json({"error": "not_found"}, HTTPStatus.NOT_FOUND)
                    return
                content_length = int(self.headers.get("Content-Length", "0"))
                if content_length > 0:
                    self._json({"error": "request_body_not_allowed"}, HTTPStatus.BAD_REQUEST)
                    return
                principal = self._principal()
                if principal is None:
                    self._json({"error": "authentication_required"}, HTTPStatus.UNAUTHORIZED)
                    return
                if not authorization.allows(principal, Permission.RUN_SIMULATION):
                    self._json({"error": "forbidden"}, HTTPStatus.FORBIDDEN)
                    return
                origin = self.headers.get("Origin")
                expected_origin = f"http://{self.headers.get('Host', '')}"
                if origin is not None and origin != expected_origin:
                    self._json({"error": "origin_not_allowed"}, HTTPStatus.FORBIDDEN)
                    return
                if not limiter.allow(self.client_address[0]):
                    self._json(
                        {"error": "rate_limit_exceeded"},
                        HTTPStatus.TOO_MANY_REQUESTS,
                    )
                    return
                alerts = use_case_factory(principal).execute()
                self._json(
                    {"status": "completed", "alerts_created": len(alerts)},
                    HTTPStatus.CREATED,
                )

            def _principal(self) -> Principal | None:
                header = self.headers.get("Authorization", "")
                prefix = "Bearer "
                if not header.startswith(prefix):
                    return None
                return authenticator.authenticate(header[len(prefix) :])

            def _require(self, permission: Permission) -> bool:
                principal = self._principal()
                if principal is None:
                    self._json(
                        {"error": "authentication_required"}, HTTPStatus.UNAUTHORIZED
                    )
                    return False
                if not authorization.allows(principal, permission):
                    self._json({"error": "forbidden"}, HTTPStatus.FORBIDDEN)
                    return False
                return True

            def log_message(self, format: str, *args: object) -> None:
                return

            def version_string(self) -> str:
                return "CyberSimAI"

            def _json(
                self, value: object, status: HTTPStatus = HTTPStatus.OK
            ) -> None:
                self._send(
                    json.dumps(value, ensure_ascii=False), "application/json", status
                )

            def _send(
                self,
                body: str,
                content_type: str,
                status: HTTPStatus = HTTPStatus.OK,
            ) -> None:
                encoded = body.encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(encoded)))
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("X-Frame-Options", "DENY")
                self.send_header("Referrer-Policy", "no-referrer")
                self.send_header("Cross-Origin-Resource-Policy", "same-origin")
                self.send_header("X-Permitted-Cross-Domain-Policies", "none")
                self.send_header(
                    "Content-Security-Policy",
                    "default-src 'none'; style-src 'self'; script-src 'self'; "
                    "connect-src 'self'; img-src 'self'; object-src 'none'; "
                    "base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
                )
                self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(encoded)

        ThreadingHTTPServer((self._host, self._port), RequestHandler).serve_forever()
