import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

FEATURES = [
    "Close", "Volume", "Daily_Return", "SMA_20", "SMA_50",
    "RSI_14", "Volatility_20"
]

def build_supervised_data(df: pd.DataFrame):
    """Features at day t predict closing price at the next available session."""
    work = df.copy()
    work["Target_Next_Close"] = work["Close"].shift(-1)
    work["Target_Date"] = pd.Series(work.index, index=work.index).shift(-1)
    work = work.dropna(subset=FEATURES + ["Target_Next_Close"])
    return work

def evaluate_and_predict(df: pd.DataFrame):
    work = build_supervised_data(df)
    if len(work) < 100:
        raise ValueError("Not enough usable observations. Select at least 6 months of data; 1 year or more is recommended.")

    X = work[FEATURES]
    y = work["Target_Next_Close"]
    split = int(len(work) * 0.8)
    if split < 50 or len(work) - split < 10:
        raise ValueError("Not enough rows for a reliable chronological train/test split.")

    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=8,
        min_samples_leaf=3,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)

    mae = mean_absolute_error(y_test, predicted)
    rmse = np.sqrt(mean_squared_error(y_test, predicted))
    r2 = r2_score(y_test, predicted)

    # Retrain using all labeled historical observations for the latest estimate.
    final_model = RandomForestRegressor(
        n_estimators=200,
        max_depth=8,
        min_samples_leaf=3,
        random_state=42,
        n_jobs=-1
    )
    final_model.fit(X, y)

    latest_features = df[FEATURES].dropna().iloc[[-1]]
    next_prediction = float(final_model.predict(latest_features)[0])

    return {
        "mae": float(mae),
        "rmse": float(rmse),
        "r2": float(r2),
        "actual": y_test.to_numpy(),
        "predicted": predicted,
        "test_dates": work["Target_Date"].iloc[split:].to_numpy(),
        "next_prediction": next_prediction,
    }
