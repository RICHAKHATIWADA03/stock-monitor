import pandas as pd
import yfinance as yf
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
COLUMNS = ["ticker", "timestamp", "open", "high", "low", "close", "volume"]

def fetch_stock_prices(ticker: str, period: str, interval: str) -> pd.DataFrame:
    df = yf.Ticker(ticker).history(period=period, interval=interval)
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker} with period {period} and interval {interval}.")
    df.index.name = "timestamp"
    df = df.reset_index()
    df.columns = df.columns.str.lower()
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["ticker"] = ticker

    df = df.dropna(subset=["open", "high", "low", "close"])

    return df[COLUMNS].reset_index(drop=True)

if __name__ == "__main__":
    for t in ["AAPL", "MSFT", "BTC-USD"]:
        for period, interval in [("1y", "1d"), ("1d", "1m")]:
            df = fetch_stock_prices(t, period, interval)
            print(t, period, interval, df.shape)
            print(df.head(3))