
import streamlit as st

from src.ui.theme import apply_theme


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

apply_theme()

st.title("Research & Methodology")
st.caption(
    "The data, experimental decisions, evaluation methods "
    "and limitations behind PROJECT AI LAB."
)

st.info(
    "A research companion to the project's three analytical "
    "areas: computer vision, time-series forecasting and market risk."
)


# ---------------------------------------------------------
# PROJECT OVERVIEW
# ---------------------------------------------------------

st.header("1. Project overview")

st.markdown(
    """
    PROJECT AI LAB is an applied Data Science platform developed
    to demonstrate how machine learning and statistical methods
    can be used to solve different analytical problems.

    The project combines three complementary areas:

    - **Computer Vision:** classification of vegetable images.
    - **Time-Series Forecasting:** prediction of Tesla closing prices.
    - **Financial Risk Analysis:** statistical analysis of returns,
      volatility, drawdowns and Value at Risk.

    The application connects experimental notebooks, trained
    machine learning models and interactive analytical interfaces.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Analytical domains", "3")

with col2:
    st.metric("Main experimental areas", "4")

with col3:
    st.metric("Forecast horizon", "20 sessions")


# ---------------------------------------------------------
# DATA SOURCES
# ---------------------------------------------------------

st.divider()
st.header("2. Data sources")

st.subheader("Computer vision dataset")

st.markdown(
    """
    The vegetable classification experiment uses a Kaggle
    vegetable image dataset.

    Four categories were selected:

    - Bean
    - Bitter Gourd
    - Bottle Gourd
    - Brinjal

    The selected subset contains 4,000 training images,
    800 validation images and 800 test images.
    """
)

st.subheader("Tesla financial dataset")

st.markdown(
    """
    The forecasting and risk experiments use daily Tesla
    historical market data downloaded using yfinance.

    **Dataset characteristics**

    - 2,993 daily observations.
    - Period: 02 January 2015 to 25 November 2026.
    - Variables: Date, Open, High, Low, Close and Volume.
    - Prices downloaded with `auto_adjust=True`.

    The dataset is a historical snapshot. It is not automatically
    refreshed by the application.
    """
)


# ---------------------------------------------------------
# COMPUTER VISION METHODOLOGY
# ---------------------------------------------------------

st.divider()
st.header("3. Computer vision methodology")

st.markdown(
    """
    The objective was to classify vegetable images into one of
    four predefined categories.

    **Selected architecture: MobileNetV2**

    MobileNetV2 was selected instead of relying solely on a
    simple convolutional neural network. Its architecture
    provides an efficient convolutional feature extractor
    suitable for image classification.

    **Recorded experimental result**

    - Test accuracy: 99.875%.
    - Selected model: MobileNetV2.
    - Number of classes: 4.

    The application accepts an image and produces a predicted
    class together with the model's class-score distribution.
    """
)

with st.expander("Important interpretation and limitations"):
    st.markdown(
        """
        - The model is restricted to four vegetable categories.
        - An unrelated image may still be assigned one of the
          four available classes.
        - Softmax scores are not calibrated probabilities.
        - High test accuracy does not automatically establish
          performance on images from different sources.
        - Duplicate images and potential dataset overlap must
          be considered when interpreting evaluation results.
        """
    )


# ---------------------------------------------------------
# TIME-SERIES FORECASTING METHODOLOGY
# ---------------------------------------------------------

st.divider()
st.header("4. Time-series forecasting methodology")

st.markdown(
    """
    The forecasting experiments investigate whether historical
    market information can help predict future Tesla closing prices.

    The project distinguishes between two experimental stages.
    """
)

st.subheader("Experiment A — Univariate GRU")

st.markdown(
    """
    **Objective:** forecast the next 20 closing prices using
    the previous 60 closing prices.

    **Architecture**
    - Input lookback: 60 observations.
    - GRU layer: 64 units.
    - Dropout: 0.2.
    - Dense output: 20 predictions.
    - Optimizer: Adam.
    - Learning rate: 0.001.
    - Loss function: Mean Squared Error.

    The final deployed model was refitted using the full
    historical series. Its associated MinMaxScaler was also
    fitted on the full historical series.
    """
)

st.warning(
    "The deployed univariate GRU and its full-history scaler "
    "are intended for inference. They do not provide an "
    "independent out-of-sample performance estimate."
)

st.subheader("Experiment B — Multivariate GRU models")

st.markdown(
    """
    **Objective:** investigate whether additional market
    information and engineered features improve forecasting.

    **B1 — OHLCV GRU**

    Uses five input variables:
    Open, High, Low, Close and Volume.

    **B2 — Engineered GRU**

    Uses OHLCV plus eight engineered features:

    1. Daily Return
    2. Moving Average 10
    3. Moving Average 20
    4. Rolling Volatility 20
    5. High-Low Range
    6. Volume Change
    7. Close/MA10 Ratio
    8. Close/MA20 Ratio

    Both models use a 60-session lookback and a 20-session
    forecasting horizon.

    The multivariate experiment uses chronological train,
    validation and test partitions. Feature and target
    scalers are fitted on training data only.
    """
)


# ---------------------------------------------------------
# FORECAST EVALUATION
# ---------------------------------------------------------

st.divider()
st.header("5. Forecast evaluation")

st.markdown(
    """
    Forecasting performance was assessed using three
    complementary metrics.
    """
)

with st.expander("Evaluation metrics"):
    st.markdown(
        """
        **Mean Absolute Error (MAE)**

        Measures the average absolute prediction error.

        **Root Mean Squared Error (RMSE)**

        Penalizes large prediction errors more heavily
        through squared loss.

        **Mean Absolute Percentage Error (MAPE)**

        Expresses average absolute errors relative to actual
        values as a percentage.

        Lower values indicate smaller errors for all three metrics.
        """
    )

st.subheader("Multivariate test results")

st.markdown(
    """
    | Model | MAE | RMSE | MAPE |
    |---|---:|---:|---:|
    | Naive Persistence | 24.938 | 33.745 | 7.053% |
    | B2 Engineered GRU | 27.751 | 36.752 | 7.623% |
    | B1 OHLCV GRU | 30.149 | 38.732 | 8.191% |
    | Drift | 30.871 | 41.282 | 8.820% |
    | Moving Average | 31.680 | 41.990 | 9.015% |
    """
)

st.markdown(
    """
    Naive persistence achieved the lowest overall errors.
    B2 performed better than B1, but neither multivariate
    GRU outperformed the naive benchmark on pooled test metrics.

    This demonstrates why simple baseline models are essential
    in forecasting research.
    """
)

st.subheader("Diebold–Mariano tests")

st.markdown(
    """
    The Diebold–Mariano test was used to compare predictive
    accuracy across forecast horizons.

    The implementation used:

    - Newey–West HAC variance estimation.
    - Bartlett kernel.
    - Maximum lag of 19.
    - Harvey–Leybourne–Newbold correction.
    - Holm adjustment for multiple comparisons.

    Results varied by forecast horizon. B2 performed better
    than B1 at horizons 1 and 10, while B1 performed better
    at horizon 20.

    Statistical significance indicates evidence of a
    predictive accuracy difference. It does not establish
    economic significance or practical superiority.
    """
)


# ---------------------------------------------------------
# FINANCIAL RISK METHODOLOGY
# ---------------------------------------------------------

st.divider()
st.header("6. Financial risk methodology")

st.markdown(
    """
    The risk analysis applies statistical concepts to Tesla's
    historical daily returns.

    **Main analytical components**
    - Simple and logarithmic returns.
    - Distribution and normality diagnostics.
    - Stationarity tests.
    - Rolling volatility.
    - Autocorrelation and ARCH effects.
    - Maximum drawdown.
    - Historical and parametric VaR/CVaR.
    - Rolling out-of-sample VaR backtesting.
    """
)

st.subheader("Risk diagnostics")

st.markdown(
    """
    The analysis found:

    - Strong evidence against normally distributed returns.
    - Evidence of conditional heteroskedasticity.
    - A maximum historical drawdown of approximately 73.63%.
    - Substantial variation in rolling volatility.
    """
)

st.subheader("VaR and CVaR")

st.markdown(
    """
    Two approaches were compared:

    **Historical VaR:** estimates loss thresholds from
    the empirical return distribution.

    **Parametric Normal VaR:** estimates thresholds under
    a normal-distribution assumption.

    CVaR estimates the average loss beyond the VaR threshold.

    A rolling estimation window of 500 previous trading days
    was used for out-of-sample VaR backtesting.
    """
)

st.markdown(
    """
    At the 99% confidence level, the parametric Normal model
    was rejected by both the Kupiec proportion-of-failures
    test and the Christoffersen conditional coverage test.

    Historical VaR was more defensible in this particular
    experiment, but this does not establish universal superiority.
    """
)


# ---------------------------------------------------------
# REPRODUCIBILITY AND PROJECT STRUCTURE
# ---------------------------------------------------------

st.divider()
st.header("7. Reproducibility and project structure")

st.markdown(
    """
    The project separates experimental analysis from
    application inference.

    | Component | Responsibility |
    |---|---|
    | `notebooks/` | Data exploration, training and evaluation |
    | `src/image_classification/` | Image classification inference |
    | `src/stock_forecasting/` | Forecasting inference |
    | `src/ui/` | Shared interface styling |
    | `pages/` | Interactive application pages |
    | `models/` | Saved trained model artifacts |
    | `data/` | Local datasets |

    The application loads saved artifacts rather than
    retraining models whenever a visitor opens a page.
    """
)

st.subheader("Reproducibility principles")

st.markdown(
    """
    - Preserve chronological data splits for time-series evaluation.
    - Fit preprocessing objects using training data only
      during model evaluation.
    - Keep model and scaler pairs consistent.
    - Record model configurations and experimental results.
    - Separate exploratory experiments from deployed artifacts.
    - Document limitations and assumptions.
    """
)


# ---------------------------------------------------------
# LIMITATIONS AND ETHICAL CONSIDERATIONS
# ---------------------------------------------------------

st.divider()
st.header("8. Limitations and responsible use")

st.markdown(
    """
    **Computer vision**
    - Classification is limited to four vegetable categories.
    - Performance may vary on images outside the training
      data distribution.

    **Forecasting**
    - Historical price patterns do not guarantee future prices.
    - The dataset is a fixed historical snapshot.
    - The deployed univariate GRU has no independent
      out-of-sample performance claim.
    - Predictive accuracy does not imply investment profitability.

    **Financial risk**
    - Risk estimates depend on historical data and modelling assumptions.
    - Extreme market events may exceed historical estimates.
    - VaR does not describe the full severity of tail losses.
    - Backtesting results do not guarantee future model reliability.

    **Responsible use**

    This platform is an educational and analytical project.
    Its outputs are not investment recommendations or
    financial advice.
    """
)


# ---------------------------------------------------------
# REFERENCES
# ---------------------------------------------------------

st.divider()
st.header("9. References and technical resources")

st.markdown(
    """
    **Project materials**
    - Notebook 03 — Univariate Tesla forecasting.
    - Notebook 04 — Multivariate forecasting experiments.
    - Notebook 05 — Financial risk analysis.
    - Project model documentation and experiment records.

    **Technical libraries and documentation**
    - [TensorFlow documentation](https://www.tensorflow.org/guide)
    - [Streamlit documentation](https://docs.streamlit.io/)
    - [Scikit-learn documentation](https://scikit-learn.org/stable/)
    - [Plotly Python documentation](https://plotly.com/python/)
    - [yfinance documentation](https://ranaroussi.github.io/yfinance/)

    These resources document the software tools used in
    the project. They are not substitutes for the academic
    literature supporting the statistical methods.
    """
)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "PROJECT AI LAB · Research & Methodology · "
    "Applied Data Science and Machine Learning"
)
