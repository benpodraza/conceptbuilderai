from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import TOOL_REGISTRY

class ToolProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=TOOL_REGISTRY)
