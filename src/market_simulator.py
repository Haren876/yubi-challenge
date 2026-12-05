
from src.market_data import MarketSnapshot


class MarketSimulator:

    def generate_scenario(self):

        prices = [
            100.00,
            100.10,
            100.05,
            100.20,
            100.15,
            100.30,
            100.25,
            100.40,
            100.35,
            100.50
        ]

        snapshots = []

        for i, price in enumerate(prices):

            snapshot = MarketSnapshot(
                best_bid=price - 0.05,
                best_ask=price + 0.05,
                bid_size=55,
                ask_size=45,
                timestamp=float(i + 1),
                last_trade_price=price,
                last_trade_size=10,
                last_trade_side="buy"
            )

            snapshots.append(snapshot)

        return snapshots
