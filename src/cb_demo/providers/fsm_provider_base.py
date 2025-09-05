# src/cb_demo/providers/fsm_provider_base.py
from __future__ import annotations
from typing import Any, Dict
from .base_provider import BaseProvider
from ..enums import StateType, DecisionType, ReasonType
from ..schemas import TransitionLog

class FSMProviderBase(BaseProvider):
    def record_transition(
        self,
        *,
        step: int,
        state: StateType,
        next_state: StateType,
        decision: DecisionType,
        reason: ReasonType,
        meta: Dict[str, Any] | None = None,
    ) -> TransitionLog:
        meta = meta or {}
        log = TransitionLog(
            step=step,
            state=state,
            next_state=next_state,
            decision=decision,
            reason=reason,
            meta=meta,
        )
        # Pydantic v2
        self.logger.log("transition", log.model_dump())
        return log
