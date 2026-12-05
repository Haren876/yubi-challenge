
from src.market_data import MarketSnapshot

market = MarketSnapshot(
    best_bid=99.0,
    best_ask=101.0,
    bid_size=80.0,
    ask_size=20.0,
    timestamp=1.0
)

print("Mid Price:", market.mid_price)
print("Market Spread:", market.market_spread)
print("Order Book Imbalance:", market.order_book_imbalance)
