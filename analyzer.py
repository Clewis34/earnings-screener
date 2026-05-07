def flag_surprise(surprise_pct):
    if surprise_pct >= 5:
        return "BEAT"
    elif surprise_pct <= -5:
        return "MISS"
    else:
        return "IN-LINE"

def analyze(results):
    for r in results:
        r['flag'] = flag_surprise(r['surprise_pct'])
    return results

def print_results(results):
    print(f"\n{'Ticker':<8} {'Actual':>8} {'Estimate':>10} {'Surprise%':>10} {'Flag':>8}")
    print("-" * 50)
    for r in results:
        print(f"{r['ticker']:<8} {r['actual_eps']:>8} {r['estimated_eps']:>10} {r['surprise_pct']:>9}% {r['flag']:>8}")