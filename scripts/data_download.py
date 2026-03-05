import yfinance as yf
import pandas as pd

ticker = "AAPL"

df = yf.download(ticker, start="2015-01-01")

# If columns are multi-index (which yfinance often returns)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

# Reset index so Date becomes a column
df.reset_index(inplace=True)

# Save clean data
df.to_csv("data/price_history_AAPL.csv", index=False)

print(df.head())