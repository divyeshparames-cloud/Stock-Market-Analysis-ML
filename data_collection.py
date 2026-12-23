import yfinance as yf

def fetch_stock_data(symbol: str, period: str = "1y"):
    """Fetch auto-adjusted daily OHLCV data for a ticker."""
    ticker = yf.Ticker(symbol)
    data = ticker.history(period=period, interval="1d", auto_adjust=True)
    if data is None or data.empty:
        return data
    data = data.rename_axis("Date")
    required = ["Open", "High", "Low", "Close", "Volume"]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")
    return data[required].dropna(subset=["Close"])
