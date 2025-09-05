from __future__ import annotations
from .base_provider_factory import BaseProviderFactory
from ..examples.registry import SCORE_REGISTRY

class ScoreProviderFactory(BaseProviderFactory):
    def __init__(self) -> None:
        super().__init__(registry=SCORE_REGISTRY)
