import pandas as pd

df = pd.read_csv("data/price_history_AAPL.csv")

df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)

# Ensure numeric values
df["Close"] = pd.to_numeric(df["Close"])

df["SMA20"] = df["Close"].rolling(20).mean()
df["SMA50"] = df["Close"].rolling(50).mean()
df["Daily_Return"] = df["Close"].pct_change()

df.dropna(inplace=True)

df.to_csv("data/features_AAPL.csv")

print(df.tail())