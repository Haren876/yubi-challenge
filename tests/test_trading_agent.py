
from src.trading_agent import TradingAgent
from src.market_data import MarketSnapshot

agent = TradingAgent()

# Test 1: Normal market conditions
snapshot = MarketSnapshot(
    best_bid=99.9,
    best_ask=100.1,
    bid_size=55,
    ask_size=45,
    timestamp=1
)

result = agent.process_market(snapshot)

print("Test 1: Normal Market")
print("Status:", result["status"])
print("Reason:", result["reason"])

assert result["status"] == "ACTIVE"
assert result["quote"] is not None

# Test 2: Inventory update
decision = agent.update_inventory(20)

print("\nTest 2: Inventory Update")
print("Approved:", decision.approved)
print("Current Inventory:", agent.inventory)

assert decision.approved is True
assert agent.inventory == 20

# Test 3: Risk limit
decision = agent.update_inventory(100)

print("\nTest 3: Risk Check")
print("Approved:", decision.approved)
print("Reason:", decision.reason)

assert decision.approved is False
assert agent.inventory == 20

print("\nAll trading agent checks passed!")
