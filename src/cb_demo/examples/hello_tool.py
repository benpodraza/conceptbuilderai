from __future__ import annotations
from typing import Any
from ..providers.tool_provider_base import ToolProviderBase
from ..schemas import ToolOutput

class HelloTool(ToolProviderBase):
    def _run(self, **kwargs: Any) -> ToolOutput:
        text = kwargs.get("text", "")
        return ToolOutput(return_code=0, summary="echo", data={"echo": text})
