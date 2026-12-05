
from src.trading_agent import TradingAgent
from src.market_data import MarketSnapshot

agent = TradingAgent()

snapshots = [
    MarketSnapshot(99.95, 100.05, 50, 50, 1),
    MarketSnapshot(100.95, 101.05, 90, 10, 2),
    MarketSnapshot(101.95, 102.05, 95, 5, 3),
]

for i, snapshot in enumerate(snapshots, start=1):
    result = agent.process_market(snapshot)

    print(f"\nMarket Update {i}")
    print("Toxicity Score:", round(result["toxicity"].score, 3))
    print("Toxicity Level:", result["toxicity"].level)
    print("Trading Status:", result["status"])

    if result["status"] == "PAUSED":
        print("Reason:", result["reason"])

print("\nToxic market scenario completed!")
