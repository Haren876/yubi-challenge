
# Adversarial Market-Making Agent

## Overview

This project implements a Python-based market-making agent designed to generate dynamic bid and ask quotes while managing inventory risk and responding to potentially toxic market conditions.

The agent uses market data analysis, order-book imbalance, price momentum, volatility estimation, toxicity detection, dynamic quote generation, and inventory risk controls.

## Key Features

- **Market Analysis:** Calculates mid-price, market spread, order-book imbalance, volatility, and momentum.
- **Toxicity Detection:** Uses order-book imbalance and momentum to estimate market toxicity.
- **Dynamic Quote Generation:** Adjusts quote spreads according to volatility and toxicity.
- **Inventory Management:** Adjusts reservation prices based on current inventory.
- **Risk Management:** Enforces maximum inventory and order-size limits.
- **Execution Simulation:** Simulates market fills against generated quotes.
- **Backtesting:** Evaluates trading performance using simulated market scenarios.
- **Adverse Selection Analysis:** Evaluates post-execution markouts.

## Project Structure

```text
yubi-challenge/
├── README.md
├── SUBMISSION.md
├── requirements.txt
├── Dockerfile
├── run_demo.py
├── run_all_tests.py
├── src/
│   ├── market_data.py
│   ├── market_analyzer.py
│   ├── toxicity_detector.py
│   ├── quote_engine.py
│   ├── risk_manager.py
│   ├── trading_agent.py
│   ├── market_simulator.py
│   ├── execution_engine.py
│   ├── account.py
│   ├── backtester.py
│   ├── markout_tracker.py
│   └── baseline_agent.py
└── tests/
    └── Automated test modules
```

## Requirements

- Python 3.12 or compatible Python 3 version.
- No third-party Python packages are currently required.


## Running the Project

### Run the Market-Making Demo

Execute the agent on a sample market scenario and display its backtesting results:

```bash
py run_demo.py
```

The demo reports market updates, fills, rejected fills, fill rate, inventory, cash, P&L, maximum drawdown, and equity curve.

The sample scenario is synthetic and designed to exercise both buy-side and sell-side execution paths. Its results are illustrative, not evidence of real-world profitability.

### Run Automated Tests

Execute all automated test modules:

```bash
py run_all_tests.py
```


## Testing and Validation

The test suite covers:

- Market data validation.
- Market metric calculations.
- Toxicity detection.
- Dynamic quote generation.
- Inventory and order-size risk limits.
- Trading-agent decisions.
- Market simulation.
- Execution and account calculations.
- Backtesting.
- Adverse selection and markout evaluation.
- Inventory stress scenarios.
- Strategy comparison.
- Quote invariants.

## Limitations

The current implementation uses a simplified market simulator and execution model. Simulated fills do not model exchange queue priority, latency, or realistic order-book matching. The toxicity score is a heuristic rather than a calibrated probability.

Compatibility with an external tournament execution interface has not yet been established and requires its official API or starter-kit specification.

