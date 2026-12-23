# Global Stock Market Analysis & ML Prediction

A beginner-friendly individual CSE (AI & ML) minor project using Python and Streamlit. It supports Indian NSE tickers (for example `TCS.NS`, `RELIANCE.NS`, `^NSEI`) and US tickers (for example `AAPL`, `MSFT`, `^GSPC`).

## Features
- Historical daily OHLCV data from Yahoo Finance through `yfinance`
- Closing-price chart with 20-day and 50-day simple moving averages
- Volume and 14-day RSI visualizations
- Random Forest regression experiment to estimate the next available session's closing price
- Chronological 80/20 train/test split
- MAE, RMSE and R² evaluation metrics
- Streamlit interactive dashboard

## Requirements
- Python 3.10 or newer
- Internet connection for retrieving market data

## Installation

### Windows (PowerShell)
```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Suggested demo
1. Select Indian Market (NSE) and Reliance Industries.
2. Choose 1y or 2y.
3. Click Analyze stock.
4. Explain the close-price chart, SMA, volume and RSI.
5. Explain the chronological test-set comparison and metrics.
6. Switch to US Market and select Apple (AAPL).

## How the ML target works
Each row uses information available at date t (close, volume, returns, moving averages, RSI and volatility) to predict the closing price at the next available trading session. The data is ordered by time. The earliest 80% of labeled rows train the model and the latest 20% are held out for testing. The final model is then retrained on all labeled rows to produce an experimental estimate after the latest available observation.

## Important limitations
- Historical price patterns do not reliably predict future prices.
- The estimate is an educational model output, not a trading signal or financial advice.
- Yahoo Finance data availability, adjustment conventions and timestamps may change.
- A chronological holdout is better than random splitting for time series, but does not eliminate regime changes, leakage risks in future feature additions, or overfitting.
- R² can be negative; that means the model performed worse than predicting the test-set mean.
- This project does not execute trades or connect to brokerage accounts.

## Folder structure
```text
Stock_Market_Analysis_Project/
├── app.py
├── data_collection.py
├── technical_analysis.py
├── prediction.py
├── requirements.txt
├── README.md
└── PROJECT_REPORT.md
```

## Future enhancements
- Add a benchmark comparison against buy-and-hold as an educational baseline.
- Add walk-forward validation and compare with a naïve last-close forecast.
- Add a watchlist and downloadable CSV report.
- Add transaction-cost-aware paper-trading simulation (no real orders).
- Add model explainability with feature importance.
