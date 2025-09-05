from __future__ import annotations
from typing import Any, Dict
from .base_provider import BaseProvider

class ContextProviderBase(BaseProvider):
    def get_context(self) -> Dict[str, Any]:
        return self._get()

    def _get(self) -> Dict[str, Any]:  # pragma: no cover - abstract-ish
        raise NotImplementedError
