
from dataclasses import dataclass

from src.market_analyzer import MarketMetrics


@dataclass(frozen=True)
class ToxicityResult:
    score: float
    level: str
    is_toxic: bool


class ToxicityDetector:

    def __init__(
        self,
        imbalance_weight=0.6,
        momentum_weight=0.4,
        momentum_scale=0.02,
        toxicity_threshold=0.65
    ):

        if imbalance_weight < 0 or momentum_weight < 0:
            raise ValueError("Weights cannot be negative")

        if imbalance_weight + momentum_weight == 0:
            raise ValueError("At least one weight must be positive")

        if momentum_scale <= 0:
            raise ValueError("Momentum scale must be positive")

        if not 0 <= toxicity_threshold <= 1:
            raise ValueError("Threshold must be between 0 and 1")

        total = imbalance_weight + momentum_weight

        self.imbalance_weight = imbalance_weight / total
        self.momentum_weight = momentum_weight / total

        self.momentum_scale = momentum_scale
        self.toxicity_threshold = toxicity_threshold

    def analyze(self, metrics: MarketMetrics) -> ToxicityResult:

        imbalance_signal = min(abs(metrics.imbalance), 1.0)

        momentum_signal = min(
            abs(metrics.momentum) / self.momentum_scale,
            1.0
        )

        score = (
            self.imbalance_weight * imbalance_signal
            + self.momentum_weight * momentum_signal
        )

        if score >= self.toxicity_threshold:
            level = "HIGH"
        elif score >= 0.4:
            level = "MEDIUM"
        else:
            level = "LOW"

        return ToxicityResult(
            score=score,
            level=level,
            is_toxic=score >= self.toxicity_threshold
        )
