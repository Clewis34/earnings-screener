import yfinance as yf

ENERGY_TICKERS = [
    "XOM", "CVX", "COP", "SLB", "EOG",
    "MPC", "PSX", "VLO", "HAL", "OXY"
]

def get_earnings_data(ticker):
    stock = yf.Ticker(ticker)
    earnings = stock.earnings_history
    if earnings is None or earnings.empty:
        return None
    latest = earnings.iloc[0]
    actual = latest['epsActual']
    estimate = latest['epsEstimate']
    surprise_pct = ((actual - estimate) / abs(estimate)) * 100
    return {
        'ticker': ticker,
        'actual_eps': round(actual, 2),
        'estimated_eps': round(estimate, 2),
        'surprise_pct': round(surprise_pct, 2)
    }

if __name__ == "__main__":
    for ticker in ENERGY_TICKERS:
        result = get_earnings_data(ticker)
        if result:
            print(result)
        else:
            print(f"{ticker}: No data available")