import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("data/spy.db")
df = pd.read_sql("SELECT * FROM spy_prices", conn)
conn.close()

# Rename columns
df.columns = ["Date", "Close"]
df["Date"] = pd.to_datetime(df["Date"])

# Function to get price on or after a target date
def get_price_after(df, target_date):
    future = df[df["Date"] >= target_date]
    if future.empty:
        return None, None
    row = future.iloc[0]
    return row["Date"], row["Close"]

results = []

for year in range(2015, 2026):
    # Get March 15 - April 15 window
    window = df[
        (df["Date"] >= f"{year}-03-15") &
        (df["Date"] <= f"{year}-04-15")
    ]
    if window.empty:
        continue

    # Best buy price in window (lowest close)
    buy_row = window.loc[window["Close"].idxmin()]
    buy_date = buy_row["Date"]
    buy_price = buy_row["Close"]

    # Get prices at 3, 6, 12 months later
    d3, p3 = get_price_after(df, buy_date + pd.DateOffset(months=3))
    d6, p6 = get_price_after(df, buy_date + pd.DateOffset(months=6))
    d12, p12 = get_price_after(df, buy_date + pd.DateOffset(months=12))

    results.append({
        "Year": year,
        "Buy Date": buy_date.strftime("%Y-%m-%d"),
        "Buy Price": round(buy_price, 2),
        "+3M Return": round((p3 - buy_price) / buy_price * 100, 1) if p3 else None,
        "+6M Return": round((p6 - buy_price) / buy_price * 100, 1) if p6 else None,
        "+12M Return": round((p12 - buy_price) / buy_price * 100, 1) if p12 else None,
    })

result_df = pd.DataFrame(results)
print(result_df.to_string(index=False))

# Probability summary
for period in ["+3M Return", "+6M Return", "+12M Return"]:
    valid = result_df[period].dropna()
    wins = (valid > 0).sum()
    total = len(valid)
    print(f"{period}: {wins}/{total} profitable ({round(wins/total*100)}%)")