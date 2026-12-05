
from src.execution_engine import ExecutionEngine
from src.account import TradingAccount
from src.quote_engine import Quote
from src.market_data import MarketSnapshot

engine = ExecutionEngine()
account = TradingAccount()

quote = Quote(
    bid_price=99.0,
    ask_price=101.0,
    reservation_price=100.0,
    quote_spread=2.0
)

# Buyer accepts our ask at 101
snapshot = MarketSnapshot(
    best_bid=100.0,
    best_ask=100.2,
    bid_size=50,
    ask_size=50,
    timestamp=1,
    last_trade_price=101.5,
    last_trade_size=5,
    last_trade_side="buy"
)

fill = engine.execute(snapshot, quote)

assert fill is not None

account.apply_fill(fill)

# Market price rises after our sell
future_market_price = 103.0

pnl = account.calculate_pnl(future_market_price)

print("ADVERSE SELECTION TEST")
print("-----------------------")
print("Execution Side:", fill.side)
print("Execution Price:", fill.price)
print("Execution Quantity:", fill.quantity)
print("Future Market Price:", future_market_price)
print("Mark-to-Market P&L:", pnl)

assert pnl < 0

print("\nAdverse selection scenario detected successfully!")
