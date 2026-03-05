import pandas as pd

# Load raw stock data
df = pd.read_csv("data/price_history_AAPL.csv", parse_dates=["Date"], index_col="Date")

# Create SMA indicators
df["SMA20"] = df["Close"].rolling(window=20).mean()
df["SMA50"] = df["Close"].rolling(window=50).mean()

# Create daily returns
df["Daily_Return"] = df["Close"].pct_change()

# Optional: Simple signal
df["Signal"] = 0
df.loc[df["SMA20"] > df["SMA50"], "Signal"] = 1   # Buy signal
df.loc[df["SMA20"] < df["SMA50"], "Signal"] = -1  # Sell signal

# Drop rows with NaN (from rolling averages)
df = df.dropna()

# Save the feature-enriched data
df.to_csv("data/engineered_features_AAPL.csv")

# Show preview
print(df.tail())