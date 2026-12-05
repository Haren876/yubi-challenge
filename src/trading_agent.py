
from src.market_analyzer import MarketAnalyzer
from src.toxicity_detector import ToxicityDetector
from src.quote_engine import DynamicQuoteEngine
from src.risk_manager import RiskManager


class TradingAgent:

    def __init__(self):
        self.analyzer = MarketAnalyzer(window_size=20)
        self.toxicity_detector = ToxicityDetector()
        self.quote_engine = DynamicQuoteEngine()
        self.risk_manager = RiskManager()

        self.inventory = 0

    def process_market(self, snapshot):

        # Step 1: Analyze market data
        metrics = self.analyzer.update(snapshot)

        # Step 2: Detect toxic market conditions
        toxicity = self.toxicity_detector.analyze(metrics)

        # Step 3: Generate dynamic bid and ask quotes
        quote = self.quote_engine.generate_quote(
            metrics,
            toxicity,
            self.inventory
        )

        # Step 4: Decide whether market-making is safe
        if toxicity.is_toxic:
            return {
                "status": "PAUSED",
                "reason": "High market toxicity",
                "metrics": metrics,
                "toxicity": toxicity,
                "quote": None
            }

        return {
            "status": "ACTIVE",
            "reason": "Market conditions acceptable",
            "metrics": metrics,
            "toxicity": toxicity,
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
