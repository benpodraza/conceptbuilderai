from enum import Enum

class StateType(str, Enum):
    START = "START"
    WORK = "WORK"
    END = "END"

class DecisionType(str, Enum):
    CONTINUE = "CONTINUE"
    END = "END"
    UNKNOWN = "UNKNOWN"

class ReasonType(str, Enum):
    STEP = "STEP"
    END_REACHED = "END_REACHED"
    MAX_STEPS_REACHED = "MAX_STEPS_REACHED"
    ERROR = "ERROR"
