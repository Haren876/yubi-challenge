
from collections import deque
from dataclasses import dataclass
from math import log, sqrt, isfinite
from statistics import pstdev

from src.market_data import MarketSnapshot


@dataclass(frozen=True)
class MarketMetrics:
    mid_price: float
    spread: float
    imbalance: float
    volatility: float
    momentum: float


class MarketAnalyzer:

    def __init__(self, window_size=20):
        if window_size < 2:
            raise ValueError("Window size must be at least 2")

        self.history = deque(maxlen=window_size)
        self.last_timestamp = None

    def update(self, snapshot: MarketSnapshot) -> MarketMetrics:

        if (
            self.last_timestamp is not None
            and snapshot.timestamp <= self.last_timestamp
        ):
            raise ValueError("Market timestamps must increase")

        mid = snapshot.mid_price

        self.history.append(mid)
        self.last_timestamp = snapshot.timestamp

        volatility = 0.0
        momentum = 0.0

        if len(self.history) >= 2:

            prices = list(self.history)

            log_returns = [
                log(prices[i] / prices[i - 1])
                for i in range(1, len(prices))
            ]

            volatility = pstdev(log_returns)

            momentum = (
                (prices[-1] - prices[0]) / prices[0]
            )

        return MarketMetrics(
            mid_price=mid,
            spread=snapshot.market_spread,
            imbalance=snapshot.order_book_imbalance,
            volatility=volatility,
            momentum=momentum
        )
