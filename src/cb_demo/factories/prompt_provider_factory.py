from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import PROMPT_REGISTRY

class PromptProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=PROMPT_REGISTRY)
