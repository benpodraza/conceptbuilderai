from __future__ import annotations
from typing import Any, Dict, Optional

class InMemoryLogger:
    """Very small in-memory logger for demo/testing."""
    def __init__(self) -> None:
        self._events = []  # list of dict

    def log(self, event_type: str, payload: Dict[str, Any]) -> None:
        self._events.append({"type": event_type, "payload": payload})

    def all(self) -> list[Dict[str, Any]]:
        return list(self._events)

    def clear(self) -> None:
        self._events.clear()

class BaseProvider:
    def __init__(self, *, provider_id: str, name: Optional[str] = None, logger: Optional[InMemoryLogger] = None, **_: Any) -> None:
        self.provider_id = provider_id
        self.name = name or provider_id
        self.logger = logger or InMemoryLogger()
