from __future__ import annotations
from typing import Any, Dict
from .base_provider import BaseProvider
from ..schemas import ToolOutput

class ToolProviderBase(BaseProvider):
    def run(self, **kwargs: Any) -> ToolOutput:
        out = self._run(**kwargs)
        if out.summary is None or not isinstance(out.summary, str) or not out.summary.strip():
            raise ValueError("ToolOutput.summary must be a non-empty string")
        if out.return_code is None:
            out.return_code = 0
        return out

    def _run(self, **kwargs: Any) -> ToolOutput:  # pragma: no cover - abstract-ish
        raise NotImplementedError
