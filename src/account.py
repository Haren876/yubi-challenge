
class TradingAccount:

    def __init__(self):
        self.cash = 0.0
        self.inventory = 0.0

    def apply_fill(self, fill):

        if fill.side == "buy":
            self.cash -= fill.price * fill.quantity
            self.inventory += fill.quantity

        elif fill.side == "sell":
            self.cash += fill.price * fill.quantity
            self.inventory -= fill.quantity

        else:
            raise ValueError("Invalid fill side")

    def calculate_pnl(self, market_price):

        return self.cash + (
            self.inventory * market_price
        )
