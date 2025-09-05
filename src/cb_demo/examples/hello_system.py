from __future__ import annotations
from typing import Any, Tuple
from ..providers.system_provider_base import SystemProviderBase
from ..enums import StateType, DecisionType, ReasonType

class HelloSystem(SystemProviderBase):
    def __init__(self, *, provider_id: str, name: str | None = None, agent=None, **kwargs: Any) -> None:
        super().__init__(provider_id=provider_id, name=name, **kwargs)
        self.agent = agent

    def _step(self) -> Tuple[StateType, DecisionType, ReasonType]:
        if self.state == StateType.START:
            # (optionally) call agent
            if self.agent:
                self.agent.run(input={"context": {"greeting": "hello", "audience": "demo"}})
            return (StateType.WORK, DecisionType.CONTINUE, ReasonType.STEP)
        elif self.state == StateType.WORK:
            return (StateType.END, DecisionType.END, ReasonType.END_REACHED)
        return (StateType.END, DecisionType.END, ReasonType.END_REACHED)
