import yfinance as yf
import pandas as pd

# Define the stock and date range
symbol = "AAPL"  # Apple stock
start_date = "2015-01-01"
end_date = "2024-12-31"

# Download data
data = yf.download(symbol, start=start_date, end=end_date)

# Show sample data
print(data.head())

# Save it as CSV
data.to_csv("data/price_history_AAPL.csv")