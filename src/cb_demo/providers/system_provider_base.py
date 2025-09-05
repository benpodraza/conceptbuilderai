from __future__ import annotations
from typing import Tuple, Any, Dict
from .fsm_provider_base import FSMProviderBase
from ..enums import StateType, DecisionType, ReasonType
from ..schemas import SystemOutput

class SystemProviderBase(FSMProviderBase):
    def __init__(self, *, provider_id: str, name: str | None = None, max_steps: int = 8, **kwargs: Any):
        super().__init__(provider_id=provider_id, name=name, **kwargs)
        self.state: StateType = StateType.START
        self.step: int = 0
        self.max_steps: int = max_steps

    def tick(self) -> SystemOutput:
        if self.step >= self.max_steps or self.state == StateType.END:
            # Already done
            return SystemOutput(state=self.state, step=self.step, done=True)
        next_state, decision, reason = self._step()
        self.record_transition(step=self.step, state=self.state, next_state=next_state, decision=decision, reason=reason, meta={})
        self.state = next_state
        self.step += 1
        done = self.state == StateType.END or self.step >= self.max_steps
        return SystemOutput(state=self.state, step=self.step, done=done)

    def _step(self) -> Tuple[StateType, DecisionType, ReasonType]:  # pragma: no cover - abstract-ish
        raise NotImplementedError
