
from src.market_simulator import MarketSimulator
from src.trading_agent import TradingAgent

simulator = MarketSimulator()
agent = TradingAgent()

snapshots = simulator.generate_scenario()

print("Starting Market Simulation")

for i, snapshot in enumerate(snapshots):

    result = agent.process_market(snapshot)

    print(f"\nMarket Update {i + 1}")
    print("Mid Price:", snapshot.mid_price)
    print("Status:", result["status"])
    print("Toxicity:", result["toxicity"].level)

    if result["quote"] is not None:
        print("Bid:", round(result["quote"].bid_price, 4))
        print("Ask:", round(result["quote"].ask_price, 4))

    assert result["status"] == "ACTIVE"

print("\nMarket simulation completed successfully!")
