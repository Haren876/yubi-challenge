
from dataclasses import dataclass
from src.market_analyzer import MarketMetrics
from src.toxicity_detector import ToxicityResult


@dataclass(frozen=True)
class Quote:
    bid_price: float
    ask_price: float
    reservation_price: float
    quote_spread: float


class DynamicQuoteEngine:

    def __init__(
        self,
        base_spread=0.02,
        volatility_factor=2.0,
        toxicity_factor=0.05,
        inventory_factor=0.001,
        max_inventory=100
    ):
        if base_spread <= 0:
            raise ValueError("Base spread must be positive")

        if max_inventory <= 0:
            raise ValueError("Maximum inventory must be positive")

        self.base_spread = base_spread
        self.volatility_factor = volatility_factor
        self.toxicity_factor = toxicity_factor
        self.inventory_factor = inventory_factor
        self.max_inventory = max_inventory

    def generate_quote(
        self,
        metrics: MarketMetrics,
        toxicity: ToxicityResult,
        inventory=0
    ) -> Quote:

        if abs(inventory) > self.max_inventory:
            raise ValueError("Inventory exceeds maximum limit")

        # Estimate fair price using market information
        fair_price = metrics.mid_price

        # Shift reservation price to manage inventory
        inventory_adjustment = (
            inventory * self.inventory_factor
        )

        reservation_price = fair_price - inventory_adjustment

        # Increase spread during volatile or toxic conditions
        dynamic_spread = (
            self.base_spread
            + self.volatility_factor * metrics.volatility
            + self.toxicity_factor * toxicity.score
        )

        half_spread = dynamic_spread / 2

        bid_price = reservation_price - half_spread
        ask_price = reservation_price + half_spread

        if bid_price <= 0:
            raise ValueError("Generated bid price is invalid")

        if bid_price >= ask_price:
            raise ValueError("Generated quotes are crossed")

        return Quote(
            bid_price=bid_price,
            ask_price=ask_price,
            reservation_price=reservation_price,
            quote_spread=dynamic_spread
        )
