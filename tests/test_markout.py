
from src.markout_tracker import MarkoutTracker
from src.execution_engine import Fill

tracker = MarkoutTracker()

# Test 1: Adverse sell
sell_fill = Fill(
    side="sell",
    price=101.0,
    quantity=5
)

sell_result = tracker.evaluate(sell_fill, 103.0)

print("Test 1: Sell Markout")
print("Markout per unit:", sell_result.markout_per_unit)
print("Total Markout:", sell_result.total_markout)
print("Adverse:", sell_result.is_adverse)

assert sell_result.total_markout == -10.0
assert sell_result.is_adverse is True

# Test 2: Favorable buy
buy_fill = Fill(
    side="buy",
    price=99.0,
    quantity=5
)

buy_result = tracker.evaluate(buy_fill, 101.0)

print("\nTest 2: Buy Markout")
print("Markout per unit:", buy_result.markout_per_unit)
print("Total Markout:", buy_result.total_markout)
print("Adverse:", buy_result.is_adverse)

assert buy_result.total_markout == 10.0
assert buy_result.is_adverse is False

print("\nAll markout checks passed!")
