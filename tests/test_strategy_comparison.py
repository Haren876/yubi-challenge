
from src.backtester import Backtester
from src.trading_agent import TradingAgent
from src.baseline_agent import FixedSpreadAgent
from src.market_data import MarketSnapshot


# Same market scenario for both strategies
snapshots = []

trade_sides = ["buy", "sell", "buy", "sell", "buy", "sell"]

for i, side in enumerate(trade_sides):

    trade_price = 100.20 if side == "buy" else 99.80

    snapshots.append(
        MarketSnapshot(
            best_bid=99.95,
            best_ask=100.05,
            bid_size=50,
            ask_size=50,
            timestamp=float(i + 1),
            last_trade_price=trade_price,
            last_trade_size=5,
            last_trade_side=side
        )
    )


# Run dynamic strategy
dynamic_backtester = Backtester(
    agent=TradingAgent()
)

dynamic_results = dynamic_backtester.run(snapshots)


# Run fixed-spread baseline
baseline_backtester = Backtester(
    agent=FixedSpreadAgent(fixed_spread=0.02)
)

baseline_results = baseline_backtester.run(snapshots)


print("STRATEGY COMPARISON")
print("---------------------------")

print("\nDynamic Strategy")
print("Fills:", dynamic_results["total_fills"])
print("P&L:", round(dynamic_results["final_pnl"], 4))
print("Drawdown:", round(dynamic_results["max_drawdown"], 4))
print("Inventory:", dynamic_results["final_inventory"])

print("\nFixed Spread Baseline")
print("Fills:", baseline_results["total_fills"])
print("P&L:", round(baseline_results["final_pnl"], 4))
print("Drawdown:", round(baseline_results["max_drawdown"], 4))
print("Inventory:", baseline_results["final_inventory"])

assert dynamic_results["total_fills"] >= 0
assert baseline_results["total_fills"] >= 0

print("\nStrategy comparison completed!")
