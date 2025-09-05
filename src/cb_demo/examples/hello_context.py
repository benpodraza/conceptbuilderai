from __future__ import annotations
from typing import Dict, Any
from ..providers.context_provider_base import ContextProviderBase

class HelloContext(ContextProviderBase):
    def _get(self) -> Dict[str, Any]:
        return {"greeting": "hello", "audience": "world"}
