
from dataclasses import dataclass


@dataclass(frozen=True)
class Fill:
    side: str
    price: float
    quantity: float


class ExecutionEngine:

    def execute(self, snapshot, quote, max_quantity=10):

        if max_quantity <= 0:
            raise ValueError("Maximum quantity must be positive")

        if snapshot.last_trade_price is None:
            return None

        if snapshot.last_trade_size is None:
            return None

        quantity = min(
            snapshot.last_trade_size,
            max_quantity
        )

        # A buyer-initiated trade can fill our passive ask
        if (
            snapshot.last_trade_side == "buy"
            and snapshot.last_trade_price >= quote.ask_price
        ):
            return Fill(
                side="sell",
                price=quote.ask_price,
                quantity=quantity
            )

        # A seller-initiated trade can fill our passive bid
        if (
            snapshot.last_trade_side == "sell"
            and snapshot.last_trade_price <= quote.bid_price
        ):
            return Fill(
                side="buy",
                price=quote.bid_price,
                quantity=quantity
            )

        return None
