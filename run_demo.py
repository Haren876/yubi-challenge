
from src.market_simulator import MarketSimulator
from src.backtester import Backtester


def main():
    print("=" * 55)
    print(" ADVERSARIAL MARKET-MAKING AGENT - DEMO")
    print("=" * 55)

    # Generate sample market data
    simulator = MarketSimulator()
    snapshots = simulator.generate_scenario()

    print(f"\nGenerated market updates: {len(snapshots)}")

    # Run the market-making agent and backtest
    backtester = Backtester()
    results = backtester.run(snapshots)

    # Display performance results
    print("\n--- BACKTEST RESULTS ---")
    print(f"Market Updates       : {results['market_updates']}")
    print(f"Total Fills          : {results['total_fills']}")
    print(f"Rejected Fills       : {results['rejected_fills']}")
    print(f"Fill Rate            : {results['fill_rate']:.2%}")
    print(f"Final Inventory      : {results['final_inventory']}")
    print(f"Final Cash           : {results['final_cash']:.4f}")
    print(f"Final P&L            : {results['final_pnl']:.4f}")
    print(f"Average P&L per Fill : {results['average_pnl_per_fill']:.4f}")
    print(f"Maximum Drawdown     : {results['max_drawdown']:.4f}")

    print("\nEquity Curve:")
    print(results["equity_curve"])

    print("\nDemo completed successfully!")


if __name__ == "__main__":
    main()
