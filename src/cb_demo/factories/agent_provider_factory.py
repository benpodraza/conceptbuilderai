from __future__ import annotations
from typing import Any
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import AGENT_REGISTRY

class AgentProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=AGENT_REGISTRY)
