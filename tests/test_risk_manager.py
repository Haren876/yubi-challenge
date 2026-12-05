
from src.risk_manager import RiskManager

risk = RiskManager(
    max_inventory=100,
    max_order_size=20
)

# Test 1: Valid order
result = risk.check_order(50, 10)
print("Test 1:", result)
assert result.approved is True

# Test 2: Order exceeds maximum order size
result = risk.check_order(50, 25)
print("\nTest 2:", result)
assert result.approved is False

# Test 3: Order exceeds inventory limit
result = risk.check_order(95, 10)
print("\nTest 3:", result)
assert result.approved is False

# Test 4: Selling reduces positive inventory
result = risk.check_order(50, -20)
print("\nTest 4:", result)
assert result.approved is True

print("\nAll risk manager checks passed!")
