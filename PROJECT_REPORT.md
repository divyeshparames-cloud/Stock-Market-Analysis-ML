# PROJECT REPORT
## Global Stock Market Analysis and Machine Learning Prediction System

**Project type:** Individual Minor Project  
**Department:** Computer Science and Engineering (Artificial Intelligence and Machine Learning)  
**Platform:** Python + Streamlit  
**Markets:** Indian NSE and US markets

## 1. Abstract
The Global Stock Market Analysis and Machine Learning Prediction System is an educational web application designed to analyze historical equity-market data from Indian and US markets. It retrieves historical daily price and volume information, calculates technical indicators such as simple moving averages and Relative Strength Index (RSI), and presents the results through interactive visualizations. A Random Forest regression model is used as an experiment to estimate the next available trading session's closing price from historical features. The model is evaluated using a chronological train/test split and metrics including Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and R-squared. The system demonstrates an end-to-end data science workflow, from data collection and preprocessing to visualization and model evaluation.

## 2. Introduction
Financial market data is time-dependent and can be difficult to interpret. This project provides a simple interface through which a user can inspect historical price movements, trading volume and selected technical indicators. It also demonstrates how a supervised machine-learning model can be trained and evaluated on time-ordered data.

## 3. Problem Statement
Beginners may find it difficult to collect historical stock data, calculate indicators, visualize price trends and understand how a machine-learning forecasting experiment is evaluated. The project combines these tasks in one accessible dashboard.

## 4. Objectives
1. Retrieve historical data for selected Indian and US market symbols.
2. Preprocess and organize the time-series data.
3. Calculate 20-day and 50-day simple moving averages.
4. Calculate daily returns, rolling volatility and 14-day RSI.
5. Train a Random Forest regression model.
6. Evaluate the model using time-ordered test data.
7. Display analysis and evaluation results in a web dashboard.

## 5. Scope
The application is intended for academic demonstration and historical data analysis. It does not provide guaranteed forecasts, investment recommendations, brokerage connectivity or automatic trading.

## 6. System Architecture
**User → Streamlit UI → Data Collection (yfinance) → Pandas Preprocessing → Technical Indicators → Feature Construction → Random Forest Model → Evaluation Metrics → Interactive Dashboard**

## 7. Software and Hardware Requirements
**Software:** Python 3.10+, Streamlit, yfinance, Pandas, NumPy, Scikit-learn, Plotly, VS Code or another Python IDE, and an internet connection.

**Hardware:** A standard laptop/desktop with 4 GB RAM or more is sufficient for this small educational dataset.

## 8. Methodology
### 8.1 Data collection
The application retrieves daily adjusted OHLCV data using `yfinance`. Indian examples include `RELIANCE.NS`, `TCS.NS`, `INFY.NS` and `^NSEI`. US examples include `AAPL`, `MSFT`, `NVDA` and `^GSPC`.

### 8.2 Preprocessing
The application checks that the required columns are present and removes rows without a closing price. Rolling indicators naturally contain missing values at the beginning of the dataset; those rows are excluded from model training.

### 8.3 Technical indicators
- SMA(20): mean closing price over the previous 20 sessions.
- SMA(50): mean closing price over the previous 50 sessions.
- Daily return: percentage change in closing price.
- Volatility(20): rolling standard deviation of daily returns.
- RSI(14): momentum indicator calculated from average gains and losses over 14 sessions.

### 8.4 Machine-learning model
A Random Forest Regressor is trained using closing price, volume, daily return, moving averages, RSI and rolling volatility. The target is the next available session's closing price. Data is split chronologically: the earliest 80% is used for training and the latest 20% for testing.

### 8.5 Evaluation
- MAE measures the average absolute prediction error.
- RMSE gives greater weight to larger errors.
- R² measures the proportion of variance explained relative to a mean baseline; it may be negative.

No performance values are pre-filled because they depend on the selected ticker and the current downloaded dataset. Record the actual results from your own project run.

## 9. Implementation
The project is divided into four main Python modules:
- `data_collection.py`: downloads historical data.
- `technical_analysis.py`: calculates indicators.
- `prediction.py`: builds features, trains and evaluates the model.
- `app.py`: provides the Streamlit user interface and visualizations.

## 10. Expected Output
The dashboard displays the latest available closing price, daily change, RSI and volume; a closing-price chart with moving averages; volume and RSI charts; test-set evaluation metrics; an actual-versus-predicted chart; and an experimental next-session estimate.

## 11. Testing
Test with at least one NSE symbol and one US symbol. Check invalid symbols, short date ranges, missing data, chart rendering and whether model evaluation is performed on later dates than training data. Save screenshots of successful runs for the final presentation.

## 12. Limitations
Market data may be delayed, incomplete or revised. A Random Forest model trained on historical observations cannot anticipate all news, economic events or structural market changes. A single chronological holdout is a basic evaluation method and does not establish reliable future performance. The output must not be treated as a trading instruction.

## 13. Future Enhancements
1. Walk-forward validation.
2. Comparison with a naïve last-close baseline.
3. Feature-importance visualization.
4. Watchlist and CSV export.
5. Benchmark and volatility comparison.
6. Paper-trading simulation without real orders.

## 14. Conclusion
The project demonstrates a complete beginner-level machine-learning application for financial time-series analysis. It integrates data retrieval, preprocessing, technical indicators, supervised learning, model evaluation and interactive visualization in a single Streamlit application. It provides a practical foundation for further study in Python, data science, machine learning and financial technology.

## 15. References
1. Python documentation: https://docs.python.org/3/
2. Streamlit documentation: https://docs.streamlit.io/
3. Pandas documentation: https://pandas.pydata.org/docs/
4. Scikit-learn documentation: https://scikit-learn.org/stable/
5. yfinance project: https://github.com/ranaroussi/yfinance
6. Plotly Python documentation: https://plotly.com/python/
