
from src.risk_manager import RiskManager

risk = RiskManager(
    max_inventory=100,
    max_order_size=20
)

# Test 1: Buying would exceed long inventory limit
result = risk.check_order(95, 10)

print("Test 1: Long Inventory Limit")
print("Approved:", result.approved)
print("Reason:", result.reason)

assert result.approved is False

# Test 2: Selling reduces long inventory
result = risk.check_order(95, -10)

print("\nTest 2: Reducing Long Inventory")
print("Approved:", result.approved)

assert result.approved is True

# Test 3: Selling would exceed short inventory limit
result = risk.check_order(-95, -10)

print("\nTest 3: Short Inventory Limit")
print("Approved:", result.approved)

assert result.approved is False

# Test 4: Buying reduces short inventory
result = risk.check_order(-95, 10)

print("\nTest 4: Reducing Short Inventory")
print("Approved:", result.approved)

assert result.approved is True

# Test 5: Existing inventory already exceeds limit
result = risk.check_order(105, -5)

print("\nTest 5: Existing Limit Breach")
print("Approved:", result.approved)

assert result.approved is False

print("\nAll inventory stress tests passed!")
