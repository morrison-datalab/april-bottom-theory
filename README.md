# April Bottom Theory

## Overview
A data-driven analysis of SPY (S&P 500 ETF) price history to test whether the March 15 - April 15 window consistently represents a strong buying opportunity.

## Findings
Based on 10 years of SPY data (2015-2026):

- **91%** probability of profit within 3 months
- **82%** probability of profit within 6 months
- **82%** probability of profit within 12 months

The only losing year at 12 months was 2022 — a historic rate hike cycle widely considered an anomaly.

## Chart
![SPY April Bottom Returns](data/april_bottom_returns.png)

## Methodology
- Pulled daily SPY closing prices using yfinance
- Stored data in SQLite database
- For each year, identified the lowest closing price between March 15 and April 15
- Measured returns at 3, 6, and 12 months from that buy point

## Conclusion
Historically, buying SPY during the March 15 - April 15 window has been a high-probability entry point, supported by 10 years of price data.
