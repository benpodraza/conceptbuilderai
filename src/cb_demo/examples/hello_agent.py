from __future__ import annotations
from typing import Any, Dict
from ..providers.agent_provider_base import AgentProviderBase
from ..schemas import AgentOutput

class HelloAgent(AgentProviderBase):
    def __init__(self, *, provider_id: str, name: str | None = None, tool=None, scorer=None, prompt=None, **kwargs: Any) -> None:
        super().__init__(provider_id=provider_id, name=name, **kwargs)
        self.tool = tool
        self.scorer = scorer
        self.prompt = prompt

    def _run(self, *, input: Dict[str, Any]) -> AgentOutput:
        prompt = self.prompt.build(input.get("context", {})) if self.prompt else "hello there"
        tool_out = self.tool.run(text=prompt) if self.tool else None
        msg = tool_out.data.get("echo") if tool_out else prompt
        score = self.scorer.score_message(msg) if self.scorer else 0.0
        return AgentOutput(score=score, message=msg)
