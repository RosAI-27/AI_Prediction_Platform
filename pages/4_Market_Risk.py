
import pandas as pd
import plotly.express as px
import streamlit as st

from src.ui.theme import apply_theme


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

apply_theme()

st.title("Market Risk")
st.caption(
    "Statistical analysis of Tesla's historical returns, "
    "volatility, drawdowns and Value at Risk."
)

st.info(
    "Experiment: Notebook 05 · Historical risk analysis "
    "and rolling out-of-sample VaR backtesting"
)


# ---------------------------------------------------------
# DATASET OVERVIEW
# ---------------------------------------------------------

st.subheader("Risk analysis overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Price observations", "2,993")

with col2:
    st.metric("Daily returns", "2,992")

with col3:
    st.metric(
        "Analysis period",
        "2015–2026",
        help="02 January 2015 to 25 November 2026",
    )

st.markdown(
    """
    This analysis examines the historical risk characteristics
    of Tesla stock using daily market data.

    It combines descriptive statistics, volatility analysis,
    drawdown measurement and statistical backtesting of
    Value at Risk estimates.
    """
)


# ---------------------------------------------------------
# RETURN DISTRIBUTION
# ---------------------------------------------------------

st.divider()
st.subheader("1. Return distribution")

st.caption(
    "Daily simple returns describe percentage changes "
    "between consecutive closing prices."
)

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:
    st.metric("Mean daily return", "+0.1720%")

with metric2:
    st.metric("Daily standard deviation", "3.5966%")

with metric3:
    st.metric("Minimum daily return", "-21.06%")

with metric4:
    st.metric("Maximum daily return", "+22.69%")

return_stats = pd.DataFrame(
    {
        "Statistic": [
            "Mean",
            "Standard deviation",
            "Minimum",
            "Maximum",
            "Skewness",
            "Excess kurtosis",
        ],
        "Simple returns": [
            0.1720,
            3.5966,
            -21.06,
            22.69,
            0.2674,
            4.442,
        ],
        "Log returns": [
            0.1075,
            3.5882,
            -23.65,
            20.45,
            -0.0733,
            4.374,
        ],
    }
)

st.dataframe(
    return_stats,
    hide_index=True,
    width="stretch",
    column_config={
        "Simple returns": st.column_config.NumberColumn(
            format="%.4f"
        ),
        "Log returns": st.column_config.NumberColumn(
            format="%.4f"
        ),
    },
)

with st.expander("Normality tests and interpretation"):
    st.markdown(
        """
        **Jarque–Bera test**

        - Statistic: 2,485.0888
        - P-value: approximately 0

        **D'Agostino–Pearson test**

        - Statistic: 339.4508
        - P-value: 1.946 × 10⁻⁷⁴

        Both tests reject the null hypothesis of normality
        at conventional significance levels.

        The positive excess kurtosis indicates heavier tails
        than a normal distribution. This matters because
        extreme daily price movements may occur more often
        than a normal model would suggest.

        These tests are sensitive to sample size. Their
        conclusions should be considered alongside visual
        diagnostics such as histograms and Q-Q plots.
        """
    )


# ---------------------------------------------------------
# STATIONARITY AND VOLATILITY
# ---------------------------------------------------------

st.divider()
st.subheader("2. Stationarity and volatility")

vol1, vol2, vol3 = st.columns(3)

with vol1:
    st.metric("20-day annualized volatility", "52.63%")

with vol2:
    st.metric("60-day annualized volatility", "54.24%")

with vol3:
    st.metric("Maximum 20-day volatility", "159.17%")

st.markdown(
    """
    Rolling volatility measures how the dispersion of daily
    returns changes over time. The high maximum indicates
    periods of substantial market instability.
    """
)

with st.expander("Stationarity and conditional heteroskedasticity"):
    st.markdown(
        """
        **Augmented Dickey–Fuller (ADF)**

        - Statistic: -55.1843
        - P-value: approximately 0

        **KPSS**

        - Statistic: 0.124178
        - P-value: 0.10 (reported upper bound)

        Together, these results support stationarity of
        daily simple returns under the respective test
        specifications.

        However, stationarity does not imply constant variance.

        **Ljung–Box tests**
        - Raw returns, lag 10: p = 0.3696
        - Raw returns, lag 20: p = 0.01896
        - Squared returns, lag 10: p = 5.99 × 10⁻⁴⁶
        - Squared returns, lag 20: p = 1.42 × 10⁻⁷⁶

        **ARCH LM test**
        - P-value: approximately 2.32 × 10⁻²⁵

        The results provide strong evidence of conditional
        heteroskedasticity and volatility clustering.
        """
    )


# ---------------------------------------------------------
# DRAWDOWN ANALYSIS
# ---------------------------------------------------------

st.divider()
st.subheader("3. Historical drawdown")

drawdown1, drawdown2, drawdown3 = st.columns(3)

with drawdown1:
    st.metric("Maximum drawdown", "-73.63%")

with drawdown2:
    st.metric("Peak date", "04 Nov 2021")

with drawdown3:
    st.metric("Trough date", "03 Jan 2023")

st.markdown(
    """
    Maximum drawdown measures the largest decline from a
    historical running peak to a subsequent trough.

    The observed maximum drawdown was approximately 73.63%.
    The peak-to-trough period lasted 425 calendar days.
    The subsequent recovery required a gain of approximately
    279.2% from the trough to regain the previous peak.
    """
)

st.warning(
    "Maximum drawdown is a historical measure. It does not "
    "indicate the maximum loss that can occur in the future."
)


# ---------------------------------------------------------
# VALUE AT RISK AND CONDITIONAL VALUE AT RISK
# ---------------------------------------------------------

st.divider()
st.subheader("4. Value at Risk and Conditional Value at Risk")

st.markdown(
    """
    Value at Risk (VaR) estimates a loss threshold at a
    specified confidence level.

    Conditional Value at Risk (CVaR), also called Expected
    Shortfall, estimates the average loss in the tail beyond
    the VaR threshold, subject to the adopted convention.
    """
)

var_table = pd.DataFrame(
    {
        "Confidence level": ["95%", "95%", "99%", "99%"],
        "Method": [
            "Historical",
            "Parametric Normal",
            "Historical",
            "Parametric Normal",
        ],
        "VaR": [5.163, 5.744, 9.028, 8.195],
        "CVaR": [7.909, 7.247, 12.625, 9.414],
    }
)

st.dataframe(
    var_table,
    hide_index=True,
    width="stretch",
    column_config={
        "VaR": st.column_config.NumberColumn(
            "VaR (%)",
            format="%.3f%%",
        ),
        "CVaR": st.column_config.NumberColumn(
            "CVaR (%)",
            format="%.3f%%",
        ),
    },
)

with st.expander("How were the risk estimates calculated?"):
    st.markdown(
        """
        **Historical method**

        Estimates tail losses using the empirical distribution
        of observed historical returns.

        **Parametric Normal method**

        Estimates tail losses under a normal-distribution
        assumption using the sample return mean and standard
        deviation.

        The normality tests above reject the normality
        assumption for this return sample. This is an important
        limitation of the parametric Normal estimates.

        These estimates use the full historical return sample.
        They are descriptive in-sample estimates and should
        not be confused with the rolling out-of-sample
        backtesting results below.
        """
    )


# ---------------------------------------------------------
# ROLLING OUT-OF-SAMPLE VAR BACKTESTING
# ---------------------------------------------------------

st.divider()
st.subheader("5. Rolling out-of-sample VaR backtesting")

st.markdown(
    """
    The backtesting experiment evaluates whether VaR estimates
    generated using historical information adequately capture
    subsequent realized losses.

    A rolling estimation window of 500 previous trading days
    was used. The evaluation period contains 2,492 observations,
    from 28 December 2016 to 25 November 2026.
    """
)

backtest_results = pd.DataFrame(
    {
        "Method": [
            "Historical",
            "Parametric Normal",
            "Historical",
            "Parametric Normal",
        ],
        "Confidence": ["95%", "95%", "99%", "99%"],
        "Expected exceptions": [124.6, 124.6, 24.92, 24.92],
        "Observed exceptions": [135, 112, 33, 47],
        "Observed exception rate (%)": [
            5.417,
            4.494,
            1.324,
            1.886,
        ],
        "Kupiec POF p-value": [
            0.34531,
            0.23902,
            0.12120,
            0.00008,
        ],
        "Conditional coverage p-value": [
            0.61874,
            0.29686,
            0.22871,
            0.00039,
        ],
    }
)

st.dataframe(
    backtest_results,
    hide_index=True,
    width="stretch",
    column_config={
        "Expected exceptions": st.column_config.NumberColumn(
            format="%.2f"
        ),
        "Observed exception rate (%)": st.column_config.NumberColumn(
            format="%.3f%%"
        ),
        "Kupiec POF p-value": st.column_config.NumberColumn(
            format="%.5f"
        ),
        "Conditional coverage p-value": st.column_config.NumberColumn(
            format="%.5f"
        ),
    },
)

# Visual comparison of observed and expected exceptions.
exception_chart_data = pd.DataFrame(
    {
        "Method": [
            "Historical 95%",
            "Parametric 95%",
            "Historical 99%",
            "Parametric 99%",
        ],
        "Expected": [124.6, 124.6, 24.92, 24.92],
        "Observed": [135, 112, 33, 47],
    }
)

exception_chart = exception_chart_data.melt(
    id_vars="Method",
    var_name="Exception type",
    value_name="Number of exceptions",
)

fig = px.bar(
    exception_chart,
    x="Method",
    y="Number of exceptions",
    color="Exception type",
    barmode="group",
    title="Expected vs observed VaR exceptions",
    text="Number of exceptions",
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#D6E0EA"),
    height=420,
    margin=dict(l=10, r=10, t=50, b=20),
    yaxis=dict(
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
    ),
)

st.plotly_chart(
    fig,
    width="stretch",
    config={"displaylogo": False},
)


# ---------------------------------------------------------
# BACKTESTING TESTS
# ---------------------------------------------------------

with st.expander("Understanding the VaR backtesting tests"):
    st.markdown(
        """
        **Kupiec Proportion of Failures (POF)**

        Tests whether the observed exception frequency is
        consistent with the expected VaR exception probability.

        **Christoffersen Independence test**

        Tests whether VaR exceptions occur independently
        over time.

        **Christoffersen Conditional Coverage test**

        Combines the frequency and independence components.

        ### Results

        - The Kupiec test does not reject the historical or
          parametric 95% and historical 99% VaR models.
        - The parametric 99% model is rejected by the Kupiec test.
        - Independence tests do not reject exception independence
          for the four specifications.
        - Conditional coverage rejects the parametric 99% model.

        A failure to reject a null hypothesis does not prove
        that a VaR model is correct.
        """
    )


# ---------------------------------------------------------
# EXCEPTION SEVERITY
# ---------------------------------------------------------

st.divider()
st.subheader("6. Exception severity")

severity = pd.DataFrame(
    {
        "Method": ["Historical 99%", "Parametric 99%"],
        "Number of exceptions": [33, 47],
        "Mean exceedance (%)": [3.024, 2.899],
        "Maximum exceedance (%)": [8.937, 11.094],
    }
)

st.dataframe(
    severity,
    hide_index=True,
    width="stretch",
    column_config={
        "Mean exceedance (%)": st.column_config.NumberColumn(
            format="%.3f%%"
        ),
        "Maximum exceedance (%)": st.column_config.NumberColumn(
            format="%.3f%%"
        ),
    },
)

st.caption(
    "Exceedance severity is descriptive. The historical and "
    "parametric exceptions may occur on overlapping dates."
)


# ---------------------------------------------------------
# MAIN FINDINGS
# ---------------------------------------------------------

st.divider()
st.subheader("7. Key findings")

st.markdown(
    """
    **1. Daily returns were not normally distributed.**

    Both normality tests rejected the normality hypothesis.
    The return distribution exhibited substantial excess kurtosis.

    **2. Volatility was time-varying.**

    Tests on squared returns and the ARCH LM test indicated
    conditional heteroskedasticity.

    **3. Historical drawdowns were substantial.**

    The maximum drawdown reached approximately 73.63%,
    illustrating the magnitude of historical downside risk.

    **4. VaR model performance depended on the confidence level.**

    The historical 99% VaR had 33 exceptions against an
    expected 24.92. The parametric Normal 99% VaR had 47
    exceptions and was rejected by the Kupiec and conditional
    coverage tests.

    **5. Model choice requires more than comparing exception counts.**

    Exception frequency, clustering, severity and the
    underlying distributional assumptions must all be considered.
    """
)

st.warning(
    "Historical VaR appeared more defensible than parametric "
    "Normal VaR at the 99% confidence level in this sample. "
    "This does not establish that historical VaR is universally "
    "superior."
)


# ---------------------------------------------------------
# LIMITATIONS
# ---------------------------------------------------------

with st.expander("Limitations and methodological considerations"):
    st.markdown(
        """
        - Tesla is a single-asset case study.
        - Historical distributions may not represent future market regimes.
        - A 500-observation estimation window provides limited
          information about extreme 99% tail quantiles.
        - Backtesting tests have finite-sample limitations and
          may have limited statistical power.
        - Exception definitions depend on the chosen threshold
          convention (greater than or greater than or equal to VaR).
        - Quantile estimation methods can affect historical VaR.
        - A statistical VaR model does not estimate the full
          distribution of extreme losses.
        - VaR and CVaR are not direct measures of investment
          profitability.

        **Reproducibility:** see Notebook 05 and the associated
        risk analysis documentation for the complete calculations,
        diagnostics and test implementations.
        """
    )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.caption(
    "PROJECT AI LAB · Market Risk · Historical risk analysis "
    "and VaR backtesting"
)
