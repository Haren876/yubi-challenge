
from dataclasses import dataclass


@dataclass(frozen=True)
class RiskDecision:
    approved: bool
    approved_quantity: float
    reason: str


class RiskManager:

    def __init__(
        self,
        max_inventory=100,
        max_order_size=20
    ):
        if max_inventory <= 0 or max_order_size <= 0:
            raise ValueError("Risk limits must be positive")

        self.max_inventory = max_inventory
        self.max_order_size = max_order_size

    def check_order(self, inventory, order_quantity):

        if abs(inventory) > self.max_inventory:
            return RiskDecision(
                False, 0, "Current inventory exceeds limit"
            )

        if order_quantity == 0:
            return RiskDecision(
                False, 0, "Order quantity cannot be zero"
            )

        if abs(order_quantity) > self.max_order_size:
            return RiskDecision(
                False, 0, "Order size exceeds limit"
            )

        new_inventory = inventory + order_quantity

        if abs(new_inventory) > self.max_inventory:
            return RiskDecision(
                False, 0, "Order would exceed inventory limit"
            )

        return RiskDecision(
            True,
            order_quantity,
            "Order approved"
        )
