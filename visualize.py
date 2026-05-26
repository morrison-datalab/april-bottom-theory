import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Connect to database
conn = sqlite3.connect("data/spy.db")
df = pd.read_sql("SELECT * FROM spy_prices", conn)
conn.close()

df.columns = ["Date", "Close"]
df["Date"] = pd.to_datetime(df["Date"])

def get_price_after(df, target_date):
    future = df[df["Date"] >= target_date]
    if future.empty:
        return None, None
    row = future.iloc[0]
    return row["Date"], row["Close"]

results = []
for year in range(2015, 2026):
    window = df[
        (df["Date"] >= f"{year}-03-15") &
        (df["Date"] <= f"{year}-04-15")
    ]
    if window.empty:
        continue
    buy_row = window.loc[window["Close"].idxmin()]
    buy_date = buy_row["Date"]
    buy_price = buy_row["Close"]
    d12, p12 = get_price_after(df, buy_date + pd.DateOffset(months=12))
    ret = round((p12 - buy_price) / buy_price * 100, 1) if p12 else None
    results.append({"Year": year, "Buy Date": buy_date, "Return": ret})

result_df = pd.DataFrame(results).dropna()

colors = ["green" if r > 0 else "red" for r in result_df["Return"]]

plt.figure(figsize=(12, 6))
bars = plt.bar(result_df["Year"].astype(str), result_df["Return"], color=colors)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("SPY 12-Month Return After Buying Mar 15 - Apr 15", fontsize=14)
plt.xlabel("Year")
plt.ylabel("12-Month Return (%)")
green_patch = mpatches.Patch(color="green", label="Profitable")
red_patch = mpatches.Patch(color="red", label="Loss")
plt.legend(handles=[green_patch, red_patch])
plt.tight_layout()
plt.savefig("data/april_bottom_returns.png", dpi=150)
plt.show()
print("Chart saved to data/april_bottom_returns.png")