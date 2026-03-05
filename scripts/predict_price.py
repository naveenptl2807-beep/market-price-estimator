import pandas as pd
import joblib

model = joblib.load("models/stock_model.pkl")

df = pd.read_csv("data/features_AAPL.csv")

latest = df[["SMA20", "SMA50", "Daily_Return"]].iloc[-1:]

prediction = model.predict(latest)

print("Predicted next close price:", prediction[0])