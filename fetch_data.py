import yfinance as yf
import pandas as pd
import sqlite3

# Fetch 10 years of SPY data
spy = yf.download("SPY", start="2015-01-01", end="2026-5-25")

# Keep only the Close price
spy = spy[["Close"]]
spy.reset_index(inplace=True)

# Save to SQLite database
conn = sqlite3.connect("data/spy.db")
spy.to_sql("spy_prices", conn, if_exists="replace", index=False)
conn.close()

print("Data saved successfully!")
print(spy.head())