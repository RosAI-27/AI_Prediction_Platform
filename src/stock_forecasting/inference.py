
"""Inference utilities for Tesla stock forecasting.

The live inference model is the final univariate GRU:
- Input: 60 historical closing prices
- Output: 20 forecast closing prices
- Scaler: models/tesla_scaler.pkl

The model is experimental. Its scaler was fitted on the full historical
series, so its forecasts must not be presented as independent test results.
"""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pandas_market_calendars as mcal


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "stock" / "TSLA_daily.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "tesla_gru_final.keras"
SCALER_PATH = PROJECT_ROOT / "models" / "tesla_scaler.pkl"

LOOKBACK = 60
HORIZON = 20


def load_stock_data(path=DATA_PATH):
    """Load and validate historical Tesla stock data."""

    df = pd.read_csv(path)

    required_columns = {"Date", "Close"}
    missing_columns = required_columns.difference(df.columns)

    if missing_columns:
        raise ValueError(
            f"Dataset is missing required columns: {sorted(missing_columns)}"
        )

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

    if df["Date"].isna().any():
        raise ValueError("The dataset contains invalid dates.")

    if df["Close"].isna().any():
        raise ValueError("The dataset contains missing or invalid closing prices.")

    if not np.isfinite(df["Close"]).all():
        raise ValueError("The dataset contains non-finite closing prices.")

    if (df["Close"] <= 0).any():
        raise ValueError("Closing prices must be strictly positive.")

    if df["Date"].duplicated().any():
        raise ValueError("The dataset contains duplicate dates.")

    df = df.sort_values("Date").reset_index(drop=True)

    if len(df) < LOOKBACK:
        raise ValueError(
            f"At least {LOOKBACK} observations are required for inference."
        )

    return df


def load_forecasting_artifacts():
    """Load the final GRU model and its matching scaler."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    if not SCALER_PATH.exists():
        raise FileNotFoundError(f"Scaler not found: {SCALER_PATH}")

    # Import TensorFlow only when the model is needed.
    from tensorflow.keras.models import load_model

    model = load_model(MODEL_PATH, compile=False)
    scaler = joblib.load(SCALER_PATH)

    if getattr(scaler, "n_features_in_", None) != 1:
        raise ValueError(
            "The saved scaler must contain exactly one feature (Close)."
        )

    if tuple(model.input_shape[1:]) != (LOOKBACK, 1):
        raise ValueError(
            f"Unexpected model input shape: {model.input_shape}. "
            f"Expected (None, {LOOKBACK}, 1)."
        )

    if tuple(model.output_shape[1:]) != (HORIZON,):
        raise ValueError(
            f"Unexpected model output shape: {model.output_shape}. "
            f"Expected (None, {HORIZON})."
        )

    return model, scaler


def get_future_trading_dates(last_date, horizon=HORIZON):
    """Return the next NYSE trading sessions after the last data date."""

    calendar = mcal.get_calendar("NYSE")

    start_date = pd.Timestamp(last_date).normalize() + pd.Timedelta(days=1)
    end_date = start_date + pd.Timedelta(days=60)

    schedule = calendar.schedule(
        start_date=start_date,
        end_date=end_date,
    )

    trading_dates = pd.DatetimeIndex(schedule.index)

    if trading_dates.tz is not None:
        trading_dates = trading_dates.tz_localize(None)

    trading_dates = trading_dates[:horizon]

    if len(trading_dates) < horizon:
        raise RuntimeError(
            f"Could not retrieve {horizon} future NYSE trading dates."
        )

    return trading_dates


def generate_forecast(df, model, scaler):
    """Generate naive persistence and GRU forecasts."""

    if len(df) < LOOKBACK:
        raise ValueError(f"At least {LOOKBACK} rows are required.")

    last_60_close = (
        df["Close"]
        .tail(LOOKBACK)
        .to_numpy(dtype=np.float64)
        .reshape(-1, 1)
    )

    # Apply the exact scaler paired with the final GRU model.
    scaled_input = scaler.transform(last_60_close)
    model_input = scaled_input.reshape(1, LOOKBACK, 1)

    # Predict 20 scaled closing prices.
    scaled_predictions = model.predict(model_input, verbose=0)

    if scaled_predictions.shape != (1, HORIZON):
        raise ValueError(
            f"Unexpected prediction shape: {scaled_predictions.shape}"
        )

    # Convert predictions back to dollar prices.
    gru_predictions = scaler.inverse_transform(
        scaled_predictions.reshape(-1, 1)
    ).flatten()

    last_close = float(df["Close"].iloc[-1])

    # Reference baseline: repeat the latest known closing price.
    naive_predictions = np.full(HORIZON, last_close)

    future_dates = get_future_trading_dates(
        df["Date"].iloc[-1],
        horizon=HORIZON,
    )

    forecast_df = pd.DataFrame(
        {
            "Forecast_Step": np.arange(1, HORIZON + 1),
            "Date": future_dates,
            "Naive_Persistence": naive_predictions,
            "GRU_Forecast": gru_predictions,
        }
    )

    return forecast_df
