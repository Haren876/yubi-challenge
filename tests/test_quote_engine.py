
from src.market_analyzer import MarketMetrics
from src.toxicity_detector import ToxicityResult
from src.quote_engine import DynamicQuoteEngine

engine = DynamicQuoteEngine()

metrics = MarketMetrics(
    mid_price=100.0,
    spread=1.0,
    imbalance=0.6,
    volatility=0.01,
    momentum=0.02
)

toxicity = ToxicityResult(
    score=0.7,
    level="HIGH",
    is_toxic=True
)

# Test 1: No inventory
quote = engine.generate_quote(metrics, toxicity, inventory=0)

print("Test 1: No Inventory")
print("Bid:", round(quote.bid_price, 4))
print("Ask:", round(quote.ask_price, 4))
print("Reservation Price:", round(quote.reservation_price, 4))
print("Quote Spread:", round(quote.quote_spread, 4))

assert quote.bid_price < quote.ask_price

# Test 2: Positive inventory
quote_long = engine.generate_quote(metrics, toxicity, inventory=50)

print("\nTest 2: Positive Inventory")
print("Bid:", round(quote_long.bid_price, 4))
print("Ask:", round(quote_long.ask_price, 4))

assert quote_long.reservation_price < 100.0

# Test 3: Negative inventory
quote_short = engine.generate_quote(metrics, toxicity, inventory=-50)

print("\nTest 3: Negative Inventory")
print("Bid:", round(quote_short.bid_price, 4))
print("Ask:", round(quote_short.ask_price, 4))

assert quote_short.reservation_price > 100.0

print("\nAll quote engine checks passed!")
