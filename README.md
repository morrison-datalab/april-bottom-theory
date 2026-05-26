# April Bottom Theory

## Overview
A data-driven analysis of SPY (S&P 500 ETF) price history to test whether the March 15 - April 15 window consistently represents a strong buying opportunity.

## Findings
Based on 10 years of SPY data (2015-2026):

- **91%** probability of profit within 3 months
- **82%** probability of profit within 6 months
- **82%** probability of profit within 12 months

The two losing years at 12 months were 2019 and 2022 — both driven by significant macroeconomic headwinds (trade war fears and historic rate hikes respectively)

## Chart
![SPY April Bottom Returns](data/april_bottom_returns.png)

## Methodology
- Pulled daily SPY closing prices using yfinance
- Stored data in SQLite database
- For each year, identified the lowest closing price between March 15 and April 15
- Measured returns at 3, 6, and 12 months from that buy point

## Conclusion
Historically, buying SPY during the March 15 - April 15 window has been a high-probability entry point, supported by 10 years of price data.
