from __future__ import annotations
from typing import Any, Dict
from .base_provider import BaseProvider

class PromptProviderBase(BaseProvider):
    def build(self, context: Dict[str, Any]) -> str:
        return self._build(context)

    def _build(self, context: Dict[str, Any]) -> str:  # pragma: no cover - abstract-ish
        raise NotImplementedError
