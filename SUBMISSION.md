# Problem 3 – Adversarial Market-Making Agent

**Candidate Name:** Haren Gamidi  
**Institution & Roll Identifier:** VIT-AP University | 23BCE7876  
**GitHub Repository Link:** [https://github.com/Haren876/yubi-challenge]
**Target Commit Hash:** 2c4a0238332fc3b13c18774c4f7427a849fb5f83

## 1. Problem Definition

The objective is to develop an automated market-making agent that generates bid and ask quotes while managing inventory exposure and reducing vulnerability to adverse selection and toxic order flow.

The system must maintain valid quotes, enforce risk limits, and respond dynamically to changing market conditions.

## 2. Solution Approach with Use Case

The agent processes incoming market snapshots and follows these steps:

1. Validates market data and calculates market metrics.
2. Estimates volatility, momentum, and order-book imbalance.
3. Calculates a heuristic toxicity score.
4. Widens spreads according to volatility and toxicity.
5. Adjusts its reservation price based on inventory.
6. Pauses new quoting when toxicity reaches the configured threshold.
7. Checks inventory and order-size limits before accepting simulated fills.

**Trade-off:** A lightweight rule-based approach was selected for interpretability and simplicity. It avoids model-training overhead but requires further calibration against real market data.

## 3. User Interface Design

A graphical user interface is not applicable. The solution uses a Python command-line execution and testing interface.

## 4. System Architecture & Technical Approach

The implementation uses modular Python components:

- `MarketSnapshot`: immutable market input representation.
- `MarketAnalyzer`: calculates mid-price, spread, imbalance, volatility, and momentum.
- `ToxicityDetector`: combines normalized imbalance and momentum signals.
- `DynamicQuoteEngine`: calculates reservation price and dynamic spread.
- `RiskManager`: enforces inventory and order-size limits.
- `ExecutionEngine` and `TradingAccount`: simulate fills and account balances.
- `Backtester` and `MarkoutTracker`: evaluate simulated performance and post-fill price movement.

The toxicity score is:

score = 0.6 * abs(imbalance) + 0.4 * min(abs(momentum) / 0.02, 1)

The dynamic spread is:

spread = base_spread + 2 * volatility + 0.05 * toxicity_score

The reservation price is adjusted by current inventory to discourage further accumulation of an existing position.

## 5. Invariants, Concurrency & Edge Conditions

Automated tests verify:

- Positive bid and ask prices.
- Bid price remains below ask price.
- Positive generated spread.
- Valid market inputs and increasing timestamps.
- Inventory remains within configured limits.
- Order size does not exceed the configured maximum.
- Toxic market conditions pause new quoting.

Tests also cover adverse selection, markouts, inventory stress, and strategy comparison.

The current implementation is single-process and sequential; concurrent order handling and synchronization are not implemented.

## 6. Empirical Benchmarks & Performance Metrics

All reported results use synthetic market snapshots and a simplified execution simulator.

In one six-update strategy comparison:

| Metric | Dynamic | Fixed spread |
|---|---:|---:|
| Fills | 6 | 6 |
| Final P&L | 0.225 | 0.300 |
| Maximum drawdown | 0.000 | 0.000 |
| Final inventory | 0 | 0 |

The fixed-spread baseline performed better in this particular scenario. This small synthetic experiment does not establish general strategy superiority.

The complete test runner successfully executed 15 test modules in the local Python 3.12 environment.

An additional 10-update synthetic execution demo produced 10 fills, a 100% fill rate, zero rejected fills, final inventory of 0, final P&L of -6.1632, and maximum drawdown of 6.2782. This controlled scenario exercises both execution sides and demonstrates that a high fill rate does not guarantee profitability.


## 7. Trade-Off Analysis & Scalability Limits

The rule-based design is easy to inspect and modify but may not capture complex order-flow toxicity. The rolling market history uses bounded memory.

At 10× throughput, sequential processing and per-update calculations could become bottlenecks. A production extension could introduce asynchronous market-data ingestion, event-driven processing, optimized rolling statistics, and synchronized risk-state management.

The execution simulator does not model exchange queue priority, latency, fees, or realistic order-book matching.

## 8. AI Assistance Audit Log (Mandatory)

**Tool used:** OpenAI ChatGPT.

AI assistance was used for implementation guidance, code generation, test-case design, debugging, and documentation.

**Flawed assumption identified:** The initial execution-model design treated a market trade occurring at or beyond our quote as sufficient evidence that our simulated order was filled. This ignores exchange queue priority and available displayed liquidity.

**Diagnosis and mitigation:** The execution model was recognized as a simplified simulation rather than a realistic exchange matching engine. Its results are therefore reported with this limitation, and no claim of live-market execution accuracy is made. A queue-aware execution model remains future work.