# src/cb_demo/providers/controller_provider_base.py
from __future__ import annotations
from typing import Any
from .base_provider import BaseProvider
from .system_provider_base import SystemProviderBase
from ..enums import ReasonType, StateType
from ..schemas import SystemOutput

class ControllerProviderBase(BaseProvider):
    def orchestrate(self, system: SystemProviderBase) -> SystemOutput:
        out = system.tick()
        while not out.done:
            out = system.tick()
        # If ended due to max-steps rather than END, record a final synthetic transition
        if system.state != StateType.END and system.step >= system.max_steps:
            self.logger.log(
                "transition",
                {
                    "type": "synthetic",
                    "payload": {
                        "reason": ReasonType.MAX_STEPS_REACHED,
                        "step": system.step,
                    },
                },
            )
        return out
