
"""Tesla stock forecasting interface."""

import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from src.stock_forecasting.inference import (
    generate_forecast,
    load_forecasting_artifacts,
    load_stock_data,
)
from src.ui.theme import apply_theme


st.set_page_config(
    page_title="Tesla Forecasting | NEXUS AI LAB",
    page_icon="📈",
    layout="wide",
)

apply_theme()


@st.cache_data
def get_stock_data():
    return load_stock_data()


@st.cache_resource
def get_model_and_scaler():
    return load_forecasting_artifacts()


st.title("📈 Tesla Stock Forecasting")
st.caption(
    "Historical price analysis and experimental 20-session GRU forecasting"
)

# Load data and artifacts.
try:
    stock_data = get_stock_data()
    model, scaler = get_model_and_scaler()
    forecast = generate_forecast(stock_data, model, scaler)

except Exception as error:
    st.error(f"Unable to load the forecasting module: {error}")
    st.stop()


# Key information.
last_date = stock_data["Date"].iloc[-1]
last_close = float(stock_data["Close"].iloc[-1])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Latest closing price",
        f"${last_close:,.2f}",
    )

with col2:
    st.metric(
        "Historical observations",
        f"{len(stock_data):,}",
    )

with col3:
    st.metric(
        "Forecast horizon",
        "20 trading sessions",
    )

st.caption(
    f"Historical data available through {last_date:%d %B %Y}. "
    "Forecasts are generated from this local CSV snapshot."
)

st.divider()


# Forecast chart.
st.subheader("Historical prices and forecast")

history = stock_data.tail(120).copy()

chart_index = pd.DatetimeIndex(
    list(history["Date"]) + list(forecast["Date"])
)

chart_data = pd.DataFrame(
    index=chart_index,
    columns=[
        "Historical Close",
        "Naive Persistence",
        "Experimental GRU",
    ],
    dtype=float,
)

chart_data.loc[history["Date"], "Historical Close"] = (
    history["Close"].to_numpy()
)

# Start both forecast lines at the last observed closing price.
chart_data.loc[last_date, "Naive Persistence"] = last_close
chart_data.loc[last_date, "Experimental GRU"] = last_close

chart_data.loc[forecast["Date"], "Naive Persistence"] = (
    forecast["Naive_Persistence"].to_numpy()
)

chart_data.loc[forecast["Date"], "Experimental GRU"] = (
    forecast["GRU_Forecast"].to_numpy()
)

st.line_chart(chart_data, height=450)

st.caption(
    "The chart displays the last 120 historical observations and the "
    "next 20 NYSE trading sessions. Forecasts are not guaranteed outcomes."
)

st.divider()


# Forecast table.


# ---------------------------------------------------------
# 20-SESSION FORECAST TABLE
# ---------------------------------------------------------

st.divider()
st.subheader("20-session forecast")
st.caption(
    "Comparison of the naive persistence benchmark and the "
    "experimental univariate GRU across the next 20 NYSE "
    "trading sessions."
)

# Prepare a separate display DataFrame.
# The original forecast DataFrame remains unchanged.
forecast_table = forecast[
    ["Date", "Naive_Persistence", "GRU_Forecast"]
].copy()

forecast_table["GRU_vs_Naive"] = (
    forecast_table["GRU_Forecast"]
    - forecast_table["Naive_Persistence"]
)

forecast_table["GRU_vs_Naive_Pct"] = (
    forecast_table["GRU_vs_Naive"]
    / forecast_table["Naive_Persistence"].replace(0, float("nan"))
) * 100

forecast_table = forecast_table.rename(
    columns={
        "Date": "Trading Date",
        "Naive_Persistence": "Naive Benchmark (USD)",
        "GRU_Forecast": "Experimental GRU (USD)",
        "GRU_vs_Naive": "GRU - Naive (USD)",
        "GRU_vs_Naive_Pct": "GRU Difference (%)",
    }
)

st.dataframe(
    forecast_table,
    hide_index=True,
    width="stretch",
    column_config={
        "Trading Date": st.column_config.DateColumn(
            "Trading Date",
            format="DD MMM YYYY",
        ),
        "Naive Benchmark (USD)": st.column_config.NumberColumn(
            "Naive Benchmark (USD)",
            format="$%.2f",
        ),
        "Experimental GRU (USD)": st.column_config.NumberColumn(
            "Experimental GRU (USD)",
            format="$%.2f",
        ),
        "GRU - Naive (USD)": st.column_config.NumberColumn(
            "GRU - Naive (USD)",
            format="$%.2f",
        ),
        "GRU Difference (%)": st.column_config.NumberColumn(
            "GRU Difference (%)",
            format="%.2f%%",
        ),
    },
)

# Downloadable forecast results.
csv_data = forecast_table.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download forecast results (CSV)",
    data=csv_data,
    file_name="tesla_20_session_forecast.csv",
    mime="text/csv",
    icon=":material/download:",
)

st.caption(
    "A positive GRU - Naive difference means the GRU predicts "
    "a higher closing price than the naive benchmark. "
    "It does not mean the GRU is more accurate."
)



# ---------------------------------------------------------
# FORECAST INTERPRETATION
# ---------------------------------------------------------

st.divider()
st.subheader("Understanding the forecast")

# Final predicted prices at the end of the 20-session horizon.
naive_final = float(forecast["Naive_Persistence"].iloc[-1])
gru_final = float(forecast["GRU_Forecast"].iloc[-1])

# Changes relative to the latest observed closing price.
naive_change = naive_final - last_close
gru_change = gru_final - last_close

naive_change_pct = (naive_change / last_close) * 100
gru_change_pct = (gru_change / last_close) * 100

# Difference between the two model predictions.
gru_vs_naive = gru_final - naive_final
gru_vs_naive_pct = (gru_vs_naive / naive_final) * 100

forecast_end_date = pd.to_datetime(
    forecast["Date"].iloc[-1]
).strftime("%d %B %Y")

# Display the horizon-end estimates.
metric_col1, metric_col2, metric_col3 = st.columns(3)

with metric_col1:
    st.metric(
        "Naive benchmark · Session 20",
        f"${naive_final:,.2f}",
        delta=f"{naive_change_pct:+.2f}% vs latest close",
    )

with metric_col2:
    st.metric(
        "Experimental GRU · Session 20",
        f"${gru_final:,.2f}",
        delta=f"{gru_change_pct:+.2f}% vs latest close",
    )

with metric_col3:
    st.metric(
        "GRU difference vs naive",
        f"${gru_vs_naive:+,.2f}",
        delta=f"{gru_vs_naive_pct:+.2f}%",
    )

st.caption(
    f"These estimates refer to the final forecast date: "
    f"{forecast_end_date}."
)

# Interpret the relative predictions.
if gru_vs_naive > 0:
    comparison_text = (
        "The experimental GRU predicts a higher closing price "
        "than the naive persistence benchmark at the end of "
        "the forecast horizon."
    )
elif gru_vs_naive < 0:
    comparison_text = (
        "The experimental GRU predicts a lower closing price "
        "than the naive persistence benchmark at the end of "
        "the forecast horizon."
    )
else:
    comparison_text = (
        "Both forecasting approaches produce the same "
        "closing-price estimate at the end of the horizon."
    )

st.markdown(comparison_text)

st.warning(
    "Interpretation limitation: a difference between two "
    "predictions does not establish which prediction is more "
    "accurate. Actual future prices are required to evaluate "
    "forecast errors."
)



# Forecast chart.
st.subheader("Historical prices and forecast")

# Standardize forecast column names.
forecast = forecast.copy()
forecast.columns = [str(column).strip() for column in forecast.columns]

# Identify the actual forecast columns returned by generate_forecast().

column_aliases = {
    "Naive_Persistence": [
        "Naive_Persistence",
        "Naive_Forecast",
        "Naive",
        "Naive Persistence",
        "Naive_Persistence_Forecast",
    ],
    "GRU_Forecast": [
        "GRU_Forecast",
        "GRU",
        "Experimental GRU",
        "Experimental_GRU",
        "GRU_Prediction",
        "Experimental_GRU_Forecast",
    ],
}


rename_columns = {}

for expected_name, possible_names in column_aliases.items():
    if expected_name not in forecast.columns:
        for possible_name in possible_names:
            if possible_name in forecast.columns:
                rename_columns[possible_name] = expected_name
                break

forecast = forecast.rename(columns=rename_columns)

required_columns = ["Date", "Naive_Persistence", "GRU_Forecast"]
missing_columns = [
    column for column in required_columns
    if column not in forecast.columns
]

if missing_columns:
    st.error(
        f"Forecast output is missing: {missing_columns}. "
        f"Available columns: {forecast.columns.tolist()}"
    )
    st.stop()

# Historical window and model visibility controls.
window_options = {
    "60 sessions": 60,
    "120 sessions": 120,
    "252 sessions (approximately 1 year)": 252,
    "All available data": len(stock_data),
}

control_col1, control_col2, control_col3 = st.columns([2, 1, 1])

with control_col1:
    selected_window = st.selectbox(
        "Historical window",
        options=list(window_options.keys()),
        index=1,
    )

with control_col2:
    show_naive = st.checkbox("Show naive benchmark", value=True)

with control_col3:
    show_gru = st.checkbox("Show experimental GRU", value=True)

history_size = min(
    window_options[selected_window],
    len(stock_data),
)

history = stock_data.tail(history_size).copy()

# Create the interactive Plotly figure.
import plotly.graph_objects as go

fig = go.Figure()

# Historical observations.
fig.add_trace(
    go.Scatter(
        x=history["Date"],
        y=history["Close"],
        mode="lines",
        name="Historical Close",
        line=dict(
            color="#D6E0EA",
            width=2,
        ),
        hovertemplate=(
            "Date: %{x|%d %b %Y}<br>"
            "Close: $%{y:,.2f}"
            "<extra></extra>"
        ),
    )
)

# Include the last observed closing price as the forecast origin.
forecast_dates = [last_date] + list(forecast["Date"])
forecast_origin = [last_close]

if show_naive:
    naive_values = forecast_origin + list(
        forecast["Naive_Persistence"]
    )

    fig.add_trace(
        go.Scatter(
            x=forecast_dates,
            y=naive_values,
            mode="lines+markers",
            name="Naive Persistence",
            line=dict(
                color="#35BDB0",
                width=2.5,
                dash="dash",
            ),
            marker=dict(size=5),
            hovertemplate=(
                "Date: %{x|%d %b %Y}<br>"
                "Naive: $%{y:,.2f}"
                "<extra></extra>"
            ),
        )
    )

if show_gru:
    gru_values = forecast_origin + list(
        forecast["GRU_Forecast"]
    )

    fig.add_trace(
        go.Scatter(
            x=forecast_dates,
            y=gru_values,
            mode="lines+markers",
            name="Experimental GRU",
            line=dict(
                color="#9B8AFB",
                width=2.5,
                dash="dash",
            ),
            marker=dict(size=5),
            hovertemplate=(
                "Date: %{x|%d %b %Y}<br>"
                "GRU: $%{y:,.2f}"
                "<extra></extra>"
            ),
        )
    )

# Apply PROJECT AI LAB styling.
fig.update_layout(
    template="plotly_dark",
    height=500,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#D6E0EA",
        family="Arial",
    ),
    margin=dict(l=20, r=20, t=30, b=20),
    hovermode="x unified",
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="left",
        x=0,
    ),
    xaxis=dict(
        title="Trading date",
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
    ),
    yaxis=dict(
        title="Closing price (USD)",
        tickprefix="$",
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
    ),
)

st.plotly_chart(
    fig,
    width="stretch",
    config={"displaylogo": False},
)

st.caption(
    f"Showing {len(history):,} historical observations and "
    "the next 20 NYSE trading sessions. "
    "Dashed lines represent forecasts, not observed prices."
)



# Model interpretation.
st.subheader("Understanding the forecasts")

gru_final = float(forecast["GRU_Forecast"].iloc[-1])
naive_final = float(forecast["Naive_Persistence"].iloc[-1])

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "GRU forecast — session 20",
        f"${gru_final:,.2f}",
        delta=f"${gru_final - last_close:,.2f}",
    )

with col2:
    st.metric(
        "Naive forecast — session 20",
        f"${naive_final:,.2f}",
        delta=f"${naive_final - last_close:,.2f}",
    )


with st.expander("About the forecasting models"):
    st.markdown(
        """
        **Naive persistence baseline**

        Repeats the latest observed closing price across all 20 forecast
        sessions. It provides a simple reference rather than a learned
        prediction.

        **Experimental GRU**

        A univariate Gated Recurrent Unit model trained on historical
        Tesla closing prices. It receives the previous 60 closing prices
        and produces 20 future price estimates.

        **Important methodological limitation**

        The deployed GRU and its scaler were fitted using the full
        historical series. Consequently, this deployment model is
        experimental and its output must not be interpreted as an
        independent out-of-sample performance result.

        The historical CSV is a fixed snapshot ending on the date shown
        above. The app does not automatically retrieve live market data.
        """
    )


st.warning(
    "This application is an academic forecasting experiment, not "
    "financial advice or an investment recommendation."
)
