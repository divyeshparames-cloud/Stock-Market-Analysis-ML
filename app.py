import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from data_collection import fetch_stock_data
from technical_analysis import add_indicators
from prediction import evaluate_and_predict

st.set_page_config(page_title="Global Stock Analysis", page_icon="📈", layout="wide")
st.title("📈 Global Stock Market Analysis & ML Prediction")
st.caption("Academic project | Historical analysis and experimental next-session forecasting")


PRESETS = {
    "Indian Market (NSE)": {
        "Reliance Industries": "RELIANCE.NS",
        "TCS": "TCS.NS",
        "Sarda Energy & Minerals": "SARDAEN.NS",
        "Anant Raj": "ANANTRAJ.NS",
        "Cupid Limited": "CUPID.NS",
        "Infosys": "INFY.NS",
        "HDFC Bank": "HDFCBANK.NS",
        "ICICI Bank": "ICICIBANK.NS",
        "SBI": "SBIN.NS",
        "Bharti Airtel": "BHARTIARTL.NS",
        "ITC": "ITC.NS",
        "L&T": "LT.NS",
        "Axis Bank": "AXISBANK.NS",
        "Kotak Bank": "KOTAKBANK.NS",
        "Tata Motors": "TATAMOTORS.NS",
        "M&M": "M&M.NS",
        "Hindustan Unilever": "HINDUNILVR.NS",
        "Sun Pharma": "SUNPHARMA.NS",
        "Maruti Suzuki": "MARUTI.NS",
        "Tata Steel": "TATASTEEL.NS",
        "NTPC": "NTPC.NS",
        "Power Grid": "POWERGRID.NS",
        "Asian Paints": "ASIANPAINT.NS",
        "Wipro": "WIPRO.NS",
        "HCL Tech": "HCLTECH.NS",
        "Tech Mahindra": "TECHM.NS",
        "Titan": "TITAN.NS",
        "Adani Ports": "ADANIPORTS.NS",
        "Coal India": "COALINDIA.NS",
        "Bajaj Finance": "BAJFINANCE.NS",
        "Bajaj Finserv": "BAJAJFINSV.NS",
        "ONGC": "ONGC.NS",
        "Nifty 50": "^NSEI",
        "Bank Nifty": "^NSEBANK"
    },

    "US Market": {
        "Apple": "AAPL",
        "Microsoft": "MSFT",
        "NVIDIA": "NVDA",
        "Amazon": "AMZN",
        "Google": "GOOGL",
        "Meta": "META",
        "Tesla": "TSLA",
        "Broadcom": "AVGO",
        "Berkshire Hathaway": "BRK-B",
        "Walmart": "WMT",
        "JPMorgan": "JPM",
        "Eli Lilly": "LLY",
        "Visa": "V",
        "Mastercard": "MA",
        "Netflix": "NFLX",
        "Oracle": "ORCL",
        "Costco": "COST",
        "Exxon Mobil": "XOM",
        "Johnson & Johnson": "JNJ",
        "Coca-Cola": "KO",
        "AMD": "AMD",
        "Salesforce": "CRM",
        "Adobe": "ADBE",
        "Intel": "INTC",
        "Cisco": "CSCO",
        "Qualcomm": "QCOM",
        "McDonald's": "MCD",
        "Bank of America": "BAC",
        "S&P 500": "^GSPC",
        "NASDAQ": "^IXIC"
    }
}

with st.sidebar:
    st.header("Settings")
    market = st.selectbox("Market", list(PRESETS.keys()))
    choice = st.selectbox("Choose a symbol", list(PRESETS[market].keys()))
    default_symbol = PRESETS[market][choice]
    symbol = st.text_input("Ticker symbol", value=default_symbol).strip().upper()
    period = st.selectbox("Historical period", ["6mo", "1y", "2y", "5y"], index=1)
    run = st.button("Analyze stock", type="primary", use_container_width=True)

st.info("Use NSE symbols with .NS (for example, INFY.NS) and US symbols such as AAPL. Data availability depends on the Yahoo Finance service.")

if run or "stock_df" not in st.session_state or st.session_state.get("last_symbol") != symbol or st.session_state.get("last_period") != period:
    if symbol:
        with st.spinner(f"Downloading {symbol} historical data..."):
            try:
                raw = fetch_stock_data(symbol, period)
                if raw.empty:
                    st.error("No data returned. Check the ticker symbol or try another period.")
                    st.stop()
                st.session_state.stock_df = add_indicators(raw)
                st.session_state.last_symbol = symbol
                st.session_state.last_period = period
            except Exception as exc:
                st.error(f"Could not retrieve data: {exc}")
                st.stop()
    else:
        st.warning("Enter a valid ticker symbol.")
        st.stop()

df = st.session_state.stock_df.copy()
latest = df.dropna(subset=["Close"]).iloc[-1]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Latest close", f"{latest['Close']:,.2f}")
prev = df["Close"].iloc[-2] if len(df) > 1 else latest["Close"]
change = latest["Close"] - prev
c2.metric("Daily change", f"{change:,.2f}", f"{(change / prev * 100):.2f}%" if prev else None)
c3.metric("RSI (14)", f"{latest['RSI_14']:.2f}" if pd.notna(latest["RSI_14"]) else "N/A")
c4.metric("Volume", f"{latest['Volume']:,.0f}" if pd.notna(latest["Volume"]) else "N/A")

st.subheader(f"{symbol} — historical price")
fig = go.Figure()
fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close", line=dict(width=2)))
fig.add_trace(go.Scatter(x=df.index, y=df["SMA_20"], name="20-day SMA"))
fig.add_trace(go.Scatter(x=df.index, y=df["SMA_50"], name="50-day SMA"))
fig.update_layout(height=430, xaxis_title="Date", yaxis_title="Price", hovermode="x unified", legend=dict(orientation="h"))
st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Trading volume")
    volume_fig = go.Figure(go.Bar(x=df.index, y=df["Volume"], name="Volume"))
    volume_fig.update_layout(height=300, xaxis_title="Date", yaxis_title="Volume")
    st.plotly_chart(volume_fig, use_container_width=True)
with right:
    st.subheader("Relative Strength Index (RSI)")
    rsi_fig = go.Figure(go.Scatter(x=df.index, y=df["RSI_14"], name="RSI"))
    rsi_fig.add_hline(y=70, line_dash="dash")
    rsi_fig.add_hline(y=30, line_dash="dash")
    rsi_fig.update_layout(height=300, yaxis_range=[0, 100], xaxis_title="Date", yaxis_title="RSI")
    st.plotly_chart(rsi_fig, use_container_width=True)

st.subheader("Machine-learning experiment")
with st.spinner("Training and evaluating a Random Forest model..."):
    try:
        result = evaluate_and_predict(df)
        m1, m2, m3 = st.columns(3)
        m1.metric("Test MAE", f"{result['mae']:,.3f}")
        m2.metric("Test RMSE", f"{result['rmse']:,.3f}")
        m3.metric("Test R²", f"{result['r2']:.3f}")
        st.metric("Experimental next-session estimate", f"{result['next_prediction']:,.2f}")
        st.caption("The estimate is generated from historical patterns. It is not a guarantee or a trading recommendation.")
        pred_fig = go.Figure()
        pred_fig.add_trace(go.Scatter(x=result["test_dates"], y=result["actual"], name="Actual close"))
        pred_fig.add_trace(go.Scatter(x=result["test_dates"], y=result["predicted"], name="Predicted close"))
        pred_fig.update_layout(height=380, title="Chronological test set: actual vs predicted", xaxis_title="Date", yaxis_title="Price")
        st.plotly_chart(pred_fig, use_container_width=True)
    except ValueError as exc:
        st.warning(str(exc))

with st.expander("View latest data table"):
    st.dataframe(df.tail(30), use_container_width=True)

st.caption("Data source: Yahoo Finance via yfinance. This educational dashboard may contain delayed, incomplete, or adjusted data.")
