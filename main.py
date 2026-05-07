import csv
from screener import get_earnings_data, ENERGY_TICKERS
from analyzer import analyze, print_results

results = []
for ticker in ENERGY_TICKERS:
    data = get_earnings_data(ticker)
    if data:
        results.append(data)

results = analyze(results)
print_results(results)

with open("earnings_results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nResults saved to earnings_results.csv")