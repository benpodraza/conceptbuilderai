from typing import Any, Dict, Optional
from pydantic import BaseModel, Field
from ..enums import StateType, DecisionType, ReasonType

class AgentOutput(BaseModel):
    score: Optional[float] = None
    message: Optional[str] = None
    agent_type: Optional[str] = None
    meta: Dict[str, Any] = Field(default_factory=dict)

class ToolOutput(BaseModel):
    return_code: int = 0
    summary: str = "ok"
    data: Dict[str, Any] = Field(default_factory=dict)

class TransitionLog(BaseModel):
    step: int
    state: StateType
    next_state: StateType
    decision: DecisionType
    reason: ReasonType
    meta: Dict[str, Any] = Field(default_factory=dict)

class SystemOutput(BaseModel):
    state: StateType
    step: int
    done: bool
