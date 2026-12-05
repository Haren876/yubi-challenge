
from src.market_data import MarketSnapshot
from src.quote_engine import Quote
from src.execution_engine import ExecutionEngine
from src.account import TradingAccount

engine = ExecutionEngine()
account = TradingAccount()

quote = Quote(
    bid_price=99.0,
    ask_price=101.0,
    reservation_price=100.0,
    quote_spread=2.0
)

# Test 1: Buyer-initiated trade fills our ask
snapshot = MarketSnapshot(
    best_bid=99.5,
    best_ask=100.5,
    bid_size=50,
    ask_size=50,
    timestamp=1,
    last_trade_price=101.5,
    last_trade_size=5,
    last_trade_side="buy"
)

fill = engine.execute(snapshot, quote)

assert fill is not None
assert fill.side == "sell"

account.apply_fill(fill)

print("Test 1: Sell Fill")
print("Fill:", fill)
print("Cash:", account.cash)
print("Inventory:", account.inventory)

# Test 2: Seller-initiated trade fills our bid
snapshot = MarketSnapshot(
    best_bid=99.5,
    best_ask=100.5,
    bid_size=50,
    ask_size=50,
    timestamp=2,
    last_trade_price=98.5,
    last_trade_size=3,
    last_trade_side="sell"
)

fill = engine.execute(snapshot, quote)

assert fill is not None
assert fill.side == "buy"

account.apply_fill(fill)

print("\nTest 2: Buy Fill")
print("Fill:", fill)
print("Cash:", account.cash)
print("Inventory:", account.inventory)

# Test 3: No fill
snapshot = MarketSnapshot(
    best_bid=99.5,
    best_ask=100.5,
    bid_size=50,
    ask_size=50,
    timestamp=3,
    last_trade_price=100.0,
    last_trade_size=2,
    last_trade_side="buy"
)

fill = engine.execute(snapshot, quote)

assert fill is None

print("\nTest 3: No Fill")
print("Fill:", fill)

print("\nFinal P&L:", account.calculate_pnl(100.0))

print("\nAll execution engine checks passed!")
