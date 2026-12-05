
import subprocess
import sys

test_modules = [
    "tests.test_market_data",
    "tests.test_market_analyzer",
    "tests.test_toxicity",
    "tests.test_quote_engine",
    "tests.test_risk_manager",
    "tests.test_trading_agent",
    "tests.test_market_simulator",
    "tests.test_execution",
    "tests.test_backtester",
    "tests.test_adverse_selection",
    "tests.test_markout",
    "tests.test_stress",
    "tests.test_strategy_comparison",
    "tests.test_toxic_market",
    "tests.test_quote_invariants",
]

for module in test_modules:
    print(f"\n{'=' * 50}")
    print(f"Running {module}")
    print('=' * 50)

    result = subprocess.run(
        [sys.executable, "-m", module],
        capture_output=False
    )

    if result.returncode != 0:
        print(f"\nFAILED: {module}")
        sys.exit(result.returncode)

print("\nALL TEST MODULES PASSED SUCCESSFULLY!")
