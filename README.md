# April Bottom Theory

## Thesis
Markets tend to find a significant low during the March 15 - April 15 window each year. This project tests whether buying SPY during that period has historically been a high-probability entry point, and by how much.

## Findings
Based on 11 years of SPY data (2015-2025):

| Period | Win Rate | Avg Return | Median Return |
|--------|----------|------------|---------------|
| 3 Months | 91% (10/11) | 10.3% | 6.1% |
| 6 Months | 82% (9/11) | 14.0% | 14.3% |
| 12 Months | 82% (9/11) | 19.0% | 16.2% |

The two losing years were 2019 and 2022 — driven by trade war uncertainty and a historic rate hike cycle respectively. Both represent significant macroeconomic anomalies.

## Chart
![SPY April Bottom Returns](data/april_bottom_returns.png)

## Methodology
- Pulled daily SPY closing prices using yfinance
- Stored data in SQLite database
- For each year, identified the lowest closing price between March 15 and April 15
- Measured returns at 3, 6, and 12 months from that entry point
- Calculated win rate, average return, and median return as central tendency measures

## Tech Stack
- Python
- SQLite (data storage)
- pandas, yfinance, matplotlib

## Conclusion
Historically, the March 15 - April 15 window has been a reliable entry point for SPY with an 82-91% win rate depending on holding period. The data suggests this seasonal pattern represents a consistent buying opportunity, with median returns ranging from 6% at 3 months to over 16% at 12 months.
