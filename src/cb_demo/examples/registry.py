from __future__ import annotations

from .hello_agent import HelloAgent
from .hello_tool import HelloTool
from .hello_context import HelloContext
from .hello_score import HelloScore
from .hello_prompt import HelloPrompt
from .hello_system import HelloSystem
from .hello_controller import HelloController

AGENT_REGISTRY = {
    "hello_agent": HelloAgent,
}
TOOL_REGISTRY = {
    "hello_tool": HelloTool,
}
CONTEXT_REGISTRY = {
    "hello_context": HelloContext,
}
SCORE_REGISTRY = {
    "hello_score": HelloScore,
}
PROMPT_REGISTRY = {
    "hello_prompt": HelloPrompt,
}
SYSTEM_REGISTRY = {
    "hello_system": HelloSystem,
}
CONTROLLER_REGISTRY = {
    "hello_controller": HelloController,
}
