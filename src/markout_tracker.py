
from dataclasses import dataclass


@dataclass(frozen=True)
class MarkoutResult:
    side: str
    execution_price: float
    future_price: float
    quantity: float
    markout_per_unit: float
    total_markout: float
    is_adverse: bool


class MarkoutTracker:

    def evaluate(self, fill, future_market_price):

        if future_market_price <= 0:
            raise ValueError("Future market price must be positive")

        if fill.side == "buy":
            markout = future_market_price - fill.price

        elif fill.side == "sell":
            markout = fill.price - future_market_price

        else:
            raise ValueError("Invalid fill side")

        total_markout = markout * fill.quantity

        return MarkoutResult(
            side=fill.side,
            execution_price=fill.price,
            future_price=future_market_price,
            quantity=fill.quantity,
            markout_per_unit=markout,
            total_markout=total_markout,
            is_adverse=markout < 0
        )
