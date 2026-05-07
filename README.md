# Energy Sector Earnings Screener

A Python-based earnings surprise screener for major energy sector stocks.

## What it does
- Pulls real EPS data (actual vs estimated) from Yahoo Finance
- Calculates earnings surprise percentage for each stock
- Flags each result as BEAT, MISS, or IN-LINE
- Outputs a clean table to the terminal
- Saves results to a CSV file

## Stocks Screened
XOM, CVX, COP, SLB, EOG, MPC, PSX, VLO, HAL, OXY

## Sample Output
Ticker    Actual  Estimate  Surprise%      Flag
MPC         3.96      3.22     22.98%      BEAT
PSX         2.38      1.71     38.89%      BEAT
VLO         2.28      1.77     29.09%      BEAT
HAL         0.55      0.55     -0.72%  IN-LINE

## Files
- screener.py — pulls earnings data from Yahoo Finance
- analyzer.py — calculates surprise percentage and applies flags
- main.py — runs the full screener and exports CSV

## Libraries
pandas, yfinance

## How to run
python3 main.py