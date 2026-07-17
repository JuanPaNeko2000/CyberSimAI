"""Servidor HTTP local y adaptador de API."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from typing import Callable

from cybersimai.application import RunAuditedSimulation
from cybersimai.infrastructure import SqliteAuditRepository
from cybersimai.presentation import JsonAlertPresenter, JsonEventPresenter
from cybersimai.security import FixedWindowRateLimiter
from cybersimai.web.dashboard import DASHBOARD_HTML


class CyberSimServer:
    def __init__(
        self,
        host: str,
        port: int,
        repository: SqliteAuditRepository,
        use_case_factory: Callable[[], RunAuditedSimulation],
        simulations_per_minute: int = 10,
    ) -> None:
        self._host = host
        self._port = port
        self._repository = repository
        self._use_case_factory = use_case_factory
        self._simulations_per_minute = simulations_per_minute

    def serve_forever(self) -> None:
        repository = self._repository
        use_case_factory = self._use_case_factory
        limiter = FixedWindowRateLimiter(self._simulations_per_minute)
        allowed_origin = f"http://{self._host}:{self._port}"

        class RequestHandler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                if self.path == "/":
                    self._send(DASHBOARD_HTML, "text/html; charset=utf-8")
                elif self.path == "/health":
                    self._json({"status": "ok"})
                elif self.path == "/api/summary":
                    self._json(repository.counts())
                elif self.path == "/api/alerts":
                    payload = JsonAlertPresenter().present(repository.list_alerts())
                    self._send(payload, "application/json")
                elif self.path == "/api/events":
                    payload = JsonEventPresenter().present(repository.list_events())
                    self._send(payload, "application/json")
                else:
                    self._json({"error": "not_found"}, HTTPStatus.NOT_FOUND)

            def do_POST(self) -> None:
                if self.path != "/api/simulations":
                    self._json({"error": "not_found"}, HTTPStatus.NOT_FOUND)
                    return
                origin = self.headers.get("Origin")
                if origin is not None and origin != allowed_origin:
                    self._json({"error": "origin_not_allowed"}, HTTPStatus.FORBIDDEN)
                    return
                if not limiter.allow(self.client_address[0]):
                    self._json(
                        {"error": "rate_limit_exceeded"},
                        HTTPStatus.TOO_MANY_REQUESTS,
                    )
                    return
                alerts = use_case_factory().execute()
                self._json(
                    {"status": "completed", "alerts_created": len(alerts)},
                    HTTPStatus.CREATED,
                )

            def log_message(self, format: str, *args: object) -> None:
                return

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
                self.send_header(
                    "Content-Security-Policy",
                    "default-src 'self'; style-src 'unsafe-inline'; "
                    "script-src 'unsafe-inline'; object-src 'none'; "
                    "base-uri 'none'; frame-ancestors 'none'",
                )
                self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(encoded)

        ThreadingHTTPServer((self._host, self._port), RequestHandler).serve_forever()
