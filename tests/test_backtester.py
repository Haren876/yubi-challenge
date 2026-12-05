
from src.backtester import Backtester
from src.market_data import MarketSnapshot


# Create repeatable market conditions
snapshots = []

trade_sides = ["buy", "sell", "buy", "sell"]

for i, side in enumerate(trade_sides):

    trade_price = 101.0 if side == "buy" else 99.0

    snapshot = MarketSnapshot(
        best_bid=99.95,
        best_ask=100.05,
        bid_size=50,
        ask_size=50,
        timestamp=float(i + 1),
        last_trade_price=trade_price,
        last_trade_size=5,
        last_trade_side=side
    )

    snapshots.append(snapshot)


# Run the backtest
backtester = Backtester(max_fill_quantity=10)

results = backtester.run(snapshots)



print("\nBACKTEST PERFORMANCE REPORT")
print("-----------------------------")

print("Market Updates:", results["market_updates"])
print("Total Fills:", results["total_fills"])
print("Rejected Fills:", results["rejected_fills"])

print("Fill Rate:", round(results["fill_rate"], 4))
print("Final Inventory:", results["final_inventory"])
print("Final Cash:", round(results["final_cash"], 4))

print("Final P&L:", round(results["final_pnl"], 4))

print(
    "Average P&L per Fill:",
    round(results["average_pnl_per_fill"], 4)
)

print("Maximum Drawdown:", round(results["max_drawdown"], 4))

assert results["market_updates"] == 4
assert results["total_fills"] == 4
assert results["rejected_fills"] == 0
assert results["final_inventory"] == 0
assert results["final_pnl"] > 0
assert results["max_drawdown"] >= 0

print("\nAll performance metric checks passed!")
