"""Control de abuso independiente del adaptador HTTP."""

from collections import defaultdict, deque
from dataclasses import dataclass, field
from time import monotonic
from typing import Callable


@dataclass(slots=True)
class FixedWindowRateLimiter:
    limit: int
    window_seconds: float = 60
    clock: Callable[[], float] = monotonic
    _requests: dict[str, deque[float]] = field(
        default_factory=lambda: defaultdict(deque), init=False
    )

    def __post_init__(self) -> None:
        if self.limit < 1 or self.window_seconds <= 0:
            raise ValueError("el límite y la ventana deben ser positivos")

    def allow(self, subject: str) -> bool:
        now = self.clock()
        boundary = now - self.window_seconds
        requests = self._requests[subject]
        while requests and requests[0] <= boundary:
            requests.popleft()
        if len(requests) >= self.limit:
            return False
        requests.append(now)
        return True
