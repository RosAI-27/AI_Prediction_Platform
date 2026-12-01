
import pandas as pd
import plotly.express as px
import streamlit as st

from src.ui.theme import apply_theme


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

apply_theme()

st.title("Model Arena")
st.caption(
    "Comparative evaluation of benchmark and deep learning "
    "models for Tesla closing-price forecasting."
)

st.info(
    "Experiment: Notebook 04 · Common chronological test period · "
    "20-session forecasting horizon"
)


# ---------------------------------------------------------
# EXPERIMENT CONTEXT
# ---------------------------------------------------------

st.subheader("The experiment")

st.markdown(
    """
    The objective was to evaluate whether multivariate GRU models
    could improve forecasting performance by incorporating
    additional market information.

    Three forecasting approaches were compared:
    - **Naive Persistence:** repeats the latest observed closing price.
    - **B1 — OHLCV GRU:** uses Open, High, Low, Close and Volume.
    - **B2 — Engineered GRU:** uses OHLCV plus eight engineered features.
    Drift and moving-average methods were also included as
    benchmark alternatives.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Lookback window", "60 sessions")

with col2:
    st.metric("Forecast horizon", "20 sessions")

with col3:
    st.metric("Test observations", "430")


# ---------------------------------------------------------
# TEST SETUP
# ---------------------------------------------------------

with st.expander("Dataset and experimental design"):
    st.markdown(
        """
        **Dataset:** Tesla daily historical market data.

        **Common observations:** 2,973, after aligning the
        multivariate experiments.

        | Partition | Period |
        |---|---|
        | Training | 02 Feb 2015 – 28 Apr 2023 |
        | Validation | 01 May 2023 – 12 Feb 2025 |
        | Testing | 13 Feb 2025 – 25 Nov 2026 |

        **Sequence construction**
        - Lookback: 60 trading sessions.
        - Forecast horizon: 20 trading sessions.
        - Training, validation and test sequences: 1,996, 430 and 430.

        **B1 features:** OHLCV (5 features).

        **B2 features:** OHLCV plus Daily Return, MA10, MA20,
        Volatility20, High-Low Range, Volume Change,
        Close/MA10 ratio and Close/MA20 ratio.

        All feature and target scalers were fitted using training
        data only. The split was chronological to avoid future
        information entering model training.
        """
    )


# ---------------------------------------------------------
# MODEL PERFORMANCE
# ---------------------------------------------------------

st.divider()
st.subheader("Overall test performance")

st.caption(
    "Lower values indicate smaller forecast errors. "
    "All results are calculated on the common test period."
)

results = pd.DataFrame(
    {
        "Model": [
            "Naive Persistence",
            "B2 — Engineered GRU",
            "B1 — OHLCV GRU",
            "Drift",
            "Moving Average",
        ],
        "MAE": [24.938, 27.751, 30.149, 30.871, 31.680],
        "RMSE": [33.745, 36.752, 38.732, 41.282, 41.990],
        "MAPE (%)": [7.053, 7.623, 8.191, 8.820, 9.015],
    }
)

best_model = results.loc[results["MAE"].idxmin(), "Model"]
best_mae = results["MAE"].min()

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric("Lowest MAE", f"{best_mae:.3f}")

with metric2:
    st.metric("Best overall model", "Naive Persistence")

with metric3:
    st.metric("B2 MAE vs naive", "+11.28%")

st.dataframe(
    results,
    hide_index=True,
    width="stretch",
    column_config={
        "MAE": st.column_config.NumberColumn(format="%.3f"),
        "RMSE": st.column_config.NumberColumn(format="%.3f"),
        "MAPE (%)": st.column_config.NumberColumn(format="%.3f%%"),
    },
)

# MAE comparison chart.
mae_chart = px.bar(
    results.sort_values("MAE", ascending=True),
    x="MAE",
    y="Model",
    orientation="h",
    text="MAE",
    title="Mean Absolute Error by model",
    labels={"MAE": "MAE (USD)", "Model": ""},
)

mae_chart.update_traces(
    texttemplate="%{text:.3f}",
    textposition="outside",
)

mae_chart.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#D6E0EA"),
    height=400,
    margin=dict(l=10, r=40, t=50, b=20),
    xaxis=dict(
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
    ),
)

st.plotly_chart(
    mae_chart,
    width="stretch",
    config={"displaylogo": False},
)


# ---------------------------------------------------------
# INTERPRETING THE METRICS
# ---------------------------------------------------------

with st.expander("What do MAE, RMSE and MAPE measure?"):
    st.markdown(
        """
        **MAE — Mean Absolute Error**

        Average absolute difference between predicted and actual
        prices. It is expressed in USD and is less sensitive to
        large individual errors than RMSE.

        **RMSE — Root Mean Squared Error**

        Square root of the average squared prediction error.
        Large errors receive greater weight.

        **MAPE — Mean Absolute Percentage Error**

        Average absolute percentage error relative to actual
        values. It provides a scale-independent percentage measure,
        but can become unstable when actual values are close to zero.

        All three metrics are error measures: lower is better.
        """
    )


# ---------------------------------------------------------
# DIEBOLD-MARIANO TESTS
# ---------------------------------------------------------

st.divider()
st.subheader("Statistical comparison: Diebold–Mariano tests")

st.markdown(
    """
    Similar error values do not necessarily mean that two models
    have statistically distinguishable predictive accuracy.

    The Diebold–Mariano (DM) test compares forecast losses while
    accounting for the time dependence introduced by overlapping
    multi-step forecasts.
    """
)

dm_results = pd.DataFrame(
    [
        ["B2 vs Naive", 1, "Naive better", "Significant"],
        ["B2 vs Naive", 5, "Naive better", "Significant"],
        ["B2 vs Naive", 10, "No significant difference", "Not significant"],
        ["B2 vs Naive", 20, "No significant difference", "Not significant"],
        ["B1 vs Naive", 1, "Naive better", "Significant"],
        ["B1 vs Naive", 5, "Naive better", "Significant"],
        ["B1 vs Naive", 10, "Naive better", "Significant"],
        ["B1 vs Naive", 20, "No significant difference", "Not significant"],
        ["B2 vs B1", 1, "B2 better", "Significant"],
        ["B2 vs B1", 5, "No significant difference", "Not significant"],
        ["B2 vs B1", 10, "B2 better", "Significant"],
        ["B2 vs B1", 20, "B1 better", "Significant"],
    ],
    columns=[
        "Comparison",
        "Forecast Horizon",
        "Interpretation",
        "Statistical Result",
    ],
)

st.dataframe(
    dm_results,
    hide_index=True,
    width="stretch",
)

with st.expander("DM test methodology and interpretation"):
    st.markdown(
        """
        **Implementation choices**

        - Newey–West HAC variance estimator.
        - Bartlett kernel.
        - Maximum lag: 19, corresponding to the 20-session
          forecast horizon.
        - Harvey–Leybourne–Newbold (HLN) small-sample correction.
        - Holm adjustment for multiple comparisons.

        **Sign convention**

        The reported loss differential is:

        `Loss(A) - Loss(B)`

        A positive mean differential indicates that model B has
        lower average loss. A negative differential indicates
        that model A has lower average loss.

        Statistical significance indicates evidence of a
        difference in predictive accuracy, not necessarily
        practical or economic importance.

        A non-significant result does not establish that two
        models are equivalent.
        """
    )


# ---------------------------------------------------------
# MAIN FINDINGS
# ---------------------------------------------------------

st.divider()
st.subheader("What did we learn?")

st.markdown(
    """
    **1. Simpler was better overall.**

    Naive persistence achieved the lowest MAE, RMSE and MAPE.
    The multivariate GRU models did not outperform this baseline
    on pooled test performance.

    **2. Feature engineering helped the GRU.**

    B2 performed better than B1 on all three pooled metrics.
    However, the improvement was not sufficient to beat
    naive persistence.

    **3. Performance depended on the forecast horizon.**

    DM tests showed that the relative performance of B1 and B2
    varied across horizons. B2 performed better than B1 at
    horizons 1 and 10, while B1 performed better at horizon 20.

    **4. Complexity is not automatically an advantage.**

    A more sophisticated architecture does not guarantee
    better forecasting accuracy. Benchmarks are essential.
    """
)

st.warning(
    "These findings apply to this dataset, test period, "
    "feature set and experimental configuration. They do not "
    "establish that naive persistence will outperform GRU models "
    "on every financial time series."
)


# ---------------------------------------------------------
# LIMITATIONS
# ---------------------------------------------------------

with st.expander("Limitations and reproducibility notes"):
    st.markdown(
        """
        - Tesla is a single-company case study; results may not
          generalize to other assets.
        - The evaluation period represents one chronological
          test window.
        - Forecast errors do not directly measure investment
          profitability or trading performance.
        - DM tests evaluate predictive loss differences, not
          economic value.
        - Non-significant results should not be interpreted as
          proof of equivalent model performance.
        - Model performance may change under different market
          regimes and data periods.

        **Reproducibility:** see Notebook 04 and the associated
        experiment documentation for preprocessing, model
        architecture, training and statistical test details.
        """
    )

st.caption(
    "PROJECT AI LAB · Model Arena · Experimental results "
    "from the Tesla forecasting study"
)
