
from src.trading_agent import TradingAgent
from src.market_data import MarketSnapshot

agent = TradingAgent()

prices = [100, 100.2, 100.1, 100.4, 100.3, 100.5]

for i, price in enumerate(prices, start=1):

    snapshot = MarketSnapshot(
        best_bid=price - 0.05,
        best_ask=price + 0.05,
        bid_size=50,
        ask_size=50,
        timestamp=float(i)
    )

    result = agent.process_market(snapshot)

    if result["status"] == "ACTIVE":
        quote = result["quote"]

        assert quote.bid_price > 0
        assert quote.ask_price > 0
        assert quote.bid_price < quote.ask_price
        assert quote.quote_spread > 0

        print(
            f"Update {i}: Bid={quote.bid_price:.4f}, "
            f"Ask={quote.ask_price:.4f} - PASS"
        )
    else:
        print(f"Update {i}: Trading paused")

print("\nAll quote invariant checks passed!")
