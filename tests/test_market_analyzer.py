
from src.market_data import MarketSnapshot
from src.market_analyzer import MarketAnalyzer


analyzer = MarketAnalyzer(window_size=5)

market_prices = [100, 101, 103, 102, 105]

for i, price in enumerate(market_prices):

    snapshot = MarketSnapshot(
        best_bid=price - 0.5,
        best_ask=price + 0.5,
        bid_size=80,
        ask_size=20,
        timestamp=float(i + 1)
    )

    metrics = analyzer.update(snapshot)

    print(f"\nMarket Update {i + 1}")
    print("Mid Price:", metrics.mid_price)
    print("Spread:", metrics.spread)
    print("Imbalance:", round(metrics.imbalance, 4))
    print("Volatility:", round(metrics.volatility, 6))
    print("Momentum:", round(metrics.momentum, 6))


assert metrics.mid_price == 105
assert metrics.volatility > 0
assert metrics.momentum > 0

print("\nAll market analyzer checks passed!")
