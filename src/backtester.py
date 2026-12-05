
from src.trading_agent import TradingAgent
from src.execution_engine import ExecutionEngine
from src.account import TradingAccount


class Backtester:

    def __init__(self, max_fill_quantity=10, agent=None):
        self.agent = agent if agent is not None else TradingAgent()
        self.execution_engine = ExecutionEngine()
        self.account = TradingAccount()
        self.max_fill_quantity = max_fill_quantity

    def run(self, snapshots):

        total_fills = 0
        rejected_fills = 0
        equity_curve = []

        peak_equity = 0.0
        max_drawdown = 0.0

        for snapshot in snapshots:

            result = self.agent.process_market(snapshot)

            if result["status"] == "ACTIVE":

                fill = self.execution_engine.execute(
                    snapshot,
                    result["quote"],
                    self.max_fill_quantity
                )

                if fill is not None:

                    quantity = (
                        fill.quantity if fill.side == "buy"
                        else -fill.quantity
                    )

                    decision = self.agent.update_inventory(quantity)

                    if decision.approved:
                        self.account.apply_fill(fill)
                        total_fills += 1
                    else:
                        rejected_fills += 1

            # Calculate account equity after every market update
            equity = self.account.calculate_pnl(
                snapshot.mid_price
            )

            equity_curve.append(equity)

            peak_equity = max(peak_equity, equity)

            drawdown = peak_equity - equity
            max_drawdown = max(max_drawdown, drawdown)

        final_pnl = equity_curve[-1] if equity_curve else 0.0

        fill_rate = (
            total_fills / len(snapshots)
            if snapshots else 0.0
        )

        average_pnl_per_fill = (
            final_pnl / total_fills
            if total_fills else 0.0
        )

        return {
            "market_updates": len(snapshots),
            "total_fills": total_fills,
            "rejected_fills": rejected_fills,
            "fill_rate": fill_rate,
            "final_inventory": self.account.inventory,
            "final_cash": self.account.cash,
            "final_pnl": final_pnl,
            "average_pnl_per_fill": average_pnl_per_fill,
            "max_drawdown": max_drawdown,
            "equity_curve": equity_curve
        }
