from __future__ import annotations
from typing import Any, Dict
from .base_provider import BaseProvider
from ..schemas import AgentOutput

class AgentProviderBase(BaseProvider):
    """Thin agent contract. Real logic lives in _run()."""
    def run(self, input: Dict[str, Any] | None = None) -> AgentOutput:
        input = input or {}
        out = self._run(input=input)
        if out.score is None:
            out.score = -1.0
        if not out.agent_type:
            out.agent_type = self.__class__.__name__
        return out

    def _run(self, *, input: Dict[str, Any]) -> AgentOutput:  # pragma: no cover - abstract-ish
        raise NotImplementedError
