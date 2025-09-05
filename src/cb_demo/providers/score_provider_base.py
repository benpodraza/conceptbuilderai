from __future__ import annotations
from .base_provider import BaseProvider

class ScoreProviderBase(BaseProvider):
    def normalize(self, score: float) -> float:
        try:
            s = float(score)
        except Exception:
            s = -1.0
        return max(min(s, 1.0), -1.0)
