from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import SYSTEM_REGISTRY

class SystemProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=SYSTEM_REGISTRY)
