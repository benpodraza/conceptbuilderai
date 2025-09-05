from __future__ import annotations
from typing import Any, Dict, Type, TypeVar
from ..providers.base_provider import BaseProvider, InMemoryLogger

T = TypeVar("T", bound=BaseProvider)

class BaseProviderFactory:
    def __init__(self, registry: Dict[str, type[T]]) -> None:
        self.registry = registry

    def create(self, provider_id: str, **kwargs: Any) -> T:
        cls = self.registry.get(provider_id)
        if not cls:
            raise KeyError(f"Unknown provider id: {provider_id}")
        # ensure a logger for all providers if not passed
        if "logger" not in kwargs or kwargs["logger"] is None:
            kwargs["logger"] = InMemoryLogger()
        return cls(provider_id=provider_id, **kwargs)  # type: ignore[arg-type]
