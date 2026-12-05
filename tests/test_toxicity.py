
from src.market_analyzer import MarketMetrics
from src.toxicity_detector import ToxicityDetector


detector = ToxicityDetector()

test_cases = [
    MarketMetrics(100, 1, 0.1, 0.001, 0.001),
    MarketMetrics(100, 1, 0.6, 0.005, 0.01),
    MarketMetrics(100, 1, 0.9, 0.02, 0.03)
]

for i, metrics in enumerate(test_cases):

    result = detector.analyze(metrics)

    print(f"\nTest Case {i + 1}")
    print("Toxicity Score:", round(result.score, 4))
    print("Toxicity Level:", result.level)
    print("Is Toxic:", result.is_toxic)


assert detector.analyze(test_cases[0]).level == "LOW"
assert detector.analyze(test_cases[1]).level == "MEDIUM"
assert detector.analyze(test_cases[2]).is_toxic is True

print("\nAll toxicity detector checks passed!")
