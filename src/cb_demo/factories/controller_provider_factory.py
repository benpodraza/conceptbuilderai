from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import CONTROLLER_REGISTRY

class ControllerProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=CONTROLLER_REGISTRY)
