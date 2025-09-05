from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import CONTEXT_REGISTRY

class ContextProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=CONTEXT_REGISTRY)
