from __future__ import annotations
from typing import Dict, Any
from ..providers.prompt_provider_base import PromptProviderBase

class HelloPrompt(PromptProviderBase):
    def _build(self, context: Dict[str, Any]) -> str:
        return f"{context.get('greeting', 'hi')} {context.get('audience', 'there')}"
