
from dataclasses import dataclass
from math import isfinite
from typing import Optional


@dataclass(frozen=True)
class MarketSnapshot:
    best_bid: float
    best_ask: float
    bid_size: float
    ask_size: float
    timestamp: float

    last_trade_price: Optional[float] = None
    last_trade_size: Optional[float] = None
    last_trade_side: Optional[str] = None

    def __post_init__(self):
        numeric_fields = {
            "best_bid": self.best_bid,
            "best_ask": self.best_ask,
            "bid_size": self.bid_size,
            "ask_size": self.ask_size,
            "timestamp": self.timestamp
        }

        for name, value in numeric_fields.items():
            if not isfinite(value):
                raise ValueError(f"{name} must be finite")

        if self.best_bid <= 0 or self.best_ask <= 0:
            raise ValueError("Prices must be positive")

        if self.best_bid >= self.best_ask:
            raise ValueError("Best bid must be below best ask")

        if self.bid_size < 0 or self.ask_size < 0:
            raise ValueError("Order sizes cannot be negative")

        if self.timestamp < 0:
            raise ValueError("Timestamp cannot be negative")

        if self.last_trade_price is not None:
            if not isfinite(self.last_trade_price) or self.last_trade_price <= 0:
                raise ValueError("Invalid last trade price")

        if self.last_trade_size is not None:
            if not isfinite(self.last_trade_size) or self.last_trade_size <= 0:
                raise ValueError("Invalid last trade size")

        if self.last_trade_side not in (None, "buy", "sell"):
            raise ValueError("Trade side must be buy, sell or None")

    @property
    def mid_price(self):
        return (self.best_bid + self.best_ask) / 2

    @property
    def market_spread(self):
        return self.best_ask - self.best_bid

    @property
    def order_book_imbalance(self):
        total = self.bid_size + self.ask_size

        if total == 0:
            return 0.0

        return (self.bid_size - self.ask_size) / total
