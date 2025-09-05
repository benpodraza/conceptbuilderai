from __future__ import annotations
from ..providers.score_provider_base import ScoreProviderBase

class HelloScore(ScoreProviderBase):
    def score_message(self, message: str) -> float:
        # trivial rule
        return 1.0 if "hello" in message.lower() else 0.2
