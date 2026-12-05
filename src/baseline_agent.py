
from src.quote_engine import Quote
from src.risk_manager import RiskManager


class FixedSpreadAgent:

    def __init__(self, fixed_spread=0.02):
        if fixed_spread <= 0:
            raise ValueError("Spread must be positive")

        self.fixed_spread = fixed_spread
        self.risk_manager = RiskManager()
        self.inventory = 0

    def process_market(self, snapshot):

        mid = snapshot.mid_price
        half_spread = self.fixed_spread / 2

        quote = Quote(
            bid_price=mid - half_spread,
            ask_price=mid + half_spread,
            reservation_price=mid,
            quote_spread=self.fixed_spread
        )

        return {
            "status": "ACTIVE",
            "reason": "Fixed spread strategy",
            "quote": quote
        }

    def check_order(self, quantity):
        return self.risk_manager.check_order(
            self.inventory,
            quantity
        )

    def update_inventory(self, quantity):
        decision = self.check_order(quantity)

        if decision.approved:
            self.inventory += decision.approved_quantity

        return decision
