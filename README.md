# PROJECT AI LAB

An interactive Data Science and Deep Learning platform built with Python and Streamlit. The project brings together computer vision, time-series forecasting, model evaluation, and financial risk analysis in one application.

**Repository:** [RosAI-27/AI_Prediction_Platform](https://github.com/RosAI-27/AI_Prediction_Platform)

## Overview

PROJECT AI LAB is an academic Data Science project designed to explore how machine learning and statistical methods can be applied to different types of data.

The application provides six dedicated workspaces:

- **Lab Overview:** Introduction to the platform and its experiments.
- **Vision Studio:** Image classification using a MobileNetV2 model.
- **Forecast Lab:** Tesla stock price forecasting with a GRU model.
- **Model Arena:** Comparative evaluation of forecasting models.
- **Market Risk:** Statistical analysis, risk measurement, and Value-at-Risk backtesting.
- **Research & Methodology:** Documentation of the experiments, methods, assumptions, and limitations.

## Technology Stack

- **Language:** Python 3.11
- **Application:** Streamlit
- **Deep Learning:** TensorFlow / Keras
- **Data processing:** NumPy, Pandas
- **Machine Learning:** Scikit-learn
- **Visualization:** Plotly, Matplotlib
- **Image processing:** Pillow
- **Model and preprocessing persistence:** Joblib
- **Trading calendar:** pandas-market-calendars

## 1. Vision Studio — Vegetable Image Classification

### Objective

Classify vegetable images into four categories using transfer learning.

### Dataset

The experiment uses four classes from a Kaggle vegetable image dataset:

- Bean
- Bitter Gourd
- Bottle Gourd
- Brinjal

| Split | Images |
|---|---:|
| Training | 4,000 |
| Validation | 800 |
| Testing | 800 |
| **Total** | **5,600** |

### Model

MobileNetV2 pretrained on ImageNet was used as the feature extraction backbone, with a custom classification head for the four target classes.

A simpler CNN was also explored, but MobileNetV2 was selected as the final model.

### Held-out test results

| Metric | Result |
|---|---:|
| Accuracy | 99.875% |
| Macro Precision | 99.88% |
| Macro Recall | 99.88% |
| Macro F1-score | 99.87% |

The model correctly classified 799 of the 800 test images.

**Important limitation:** These results describe performance on the selected dataset and its test split. They do not establish equivalent performance on arbitrary real-world vegetable photographs. The model is restricted to four classes and does not currently provide an unknown-class rejection mechanism. Its softmax scores should not be interpreted as calibrated probabilities.

Detailed evaluation: [`docs/vegetable_classifier_evaluation.md`](docs/vegetable_classifier_evaluation.md)

## 2. Forecast Lab — Tesla Stock Forecasting

### Objective

Explore the use of recurrent neural networks for forecasting Tesla's adjusted closing price.

### Dataset

Historical daily TSLA market data:

- Period: 2 January 2015 – 25 November 2026
- Observations: 2,993
- Variables: Date, Open, High, Low, Close, Volume
- Forecast horizon: 20 trading sessions

The deployed forecasting model uses the adjusted closing price as its input.

### Model

A univariate GRU architecture was developed using:

- 60 historical observations as the input window
- 20 predicted values as the output horizon
- 64 GRU units
- Dropout rate of 0.2
- A dense output layer

The application compares the GRU forecast with a naive persistence forecast, which assumes that future prices remain equal to the latest observed closing price.

### Evaluation findings

In the original chronological evaluation experiment:

| Model | MAE | RMSE |
|---|---:|---:|
| GRU | 27.35 | 35.99 |
| Naive Persistence | 24.94 | 33.75 |

The GRU did not outperform the naive baseline on the held-out test period.

This is an important experimental finding: a more complex model is not necessarily a more accurate forecasting method.

**Deployment qualification:** The application uses a final refitted GRU checkpoint for generating a 20-session forecast. Its associated scaler was fitted using the full historical series. The deployed forecast should therefore be treated as an experimental demonstration, not as an independently validated out-of-sample result.

Detailed evaluation: [`docs/stock_forecasting_evaluation.md`](docs/stock_forecasting_evaluation.md)

## 3. Model Arena — Forecasting Model Comparison

Model Arena compares several forecasting approaches using a common chronological evaluation period.

### Models evaluated

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Naive Persistence | 24.938 | 33.745 | 7.053% |
| B2 Engineered GRU | 27.751 | 36.752 | 7.623% |
| B1 OHLCV GRU | 30.149 | 38.732 | 8.191% |
| Drift | 30.871 | 41.282 | 8.820% |
| Moving Average | 31.680 | 41.990 | 9.015% |

### Experimental design

The comparison uses 2,973 common observations and a chronological split:

| Split | Period |
|---|---|
| Training | 2 Feb 2015 – 28 Apr 2023 |
| Validation | 1 May 2023 – 12 Feb 2025 |
| Testing | 13 Feb 2025 – 25 Nov 2026 |

Two GRU configurations were evaluated:

- **B1:** Open, High, Low, Close, Volume.
- **B2:** OHLCV variables plus eight engineered features, including returns, moving averages, rolling volatility, price range, and volume change.

Diebold-Mariano tests with Newey-West HAC variance estimation, Harvey-Leybourne-Newbold adjustment, and Holm correction were used to compare predictive accuracy across forecast horizons.

### Main finding

B2 outperformed B1 on some forecast horizons, but neither GRU configuration outperformed the naive persistence baseline overall.

The statistical tests evaluate differences in predictive loss. A statistically insignificant result should not be interpreted as proof that two models are equivalent.

## 4. Market Risk — Financial Risk Analysis

The Market Risk workspace examines historical TSLA returns and evaluates several risk measures.

### Analysis components

- Simple and logarithmic returns
- Descriptive statistics and return distributions
- Normality tests
- Stationarity tests
- Autocorrelation and ARCH-effect diagnostics
- Rolling volatility
- Maximum drawdown
- Historical and parametric Value-at-Risk (VaR)
- Conditional Value-at-Risk (CVaR)
- Out-of-sample rolling VaR backtesting

### Selected findings

| Risk measure | Result |
|---|---:|
| Maximum drawdown | -73.63% |
| Historical VaR (95%) | 5.163% |
| Historical CVaR (95%) | 7.909% |
| Historical VaR (99%) | 9.028% |
| Historical CVaR (99%) | 12.625% |

A rolling 500-trading-day estimation window was used for the out-of-sample VaR backtesting experiment.

The parametric normal VaR model at the 99% confidence level failed the conditional coverage test. This indicates that its exception frequency and independence assumptions were not jointly supported by the backtesting results.

These findings illustrate the limitations of simplified distributional assumptions when modelling financial returns.

## Repository Structure

```text
AI_Prediction_Platform/
│
├── app.py
├── pages/
│   ├── 0_Lab_Overview.py
│   ├── 1_Vision_Studio.py
│   ├── 2_Forecast_Lab.py
│   ├── 3_Model_Arena.py
│   ├── 4_Market_Risk.py
│   └── 5_Research_Methodology.py
│
├── src/
│   └── stock_forecasting/
│       └── inference.py
│
├── data/
├── models/
├── notebooks/
├── reports/
├── docs/
│
├── .streamlit/
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Local Execution

### 1. Clone the repository

```bash
git clone https://github.com/RosAI-27/AI_Prediction_Platform.git
cd AI_Prediction_Platform
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare local data and model artifacts

The application relies on local datasets and saved model artifacts.

The required files must be placed in their expected locations before running the corresponding features. Consult `data/README.md` and `models/README.md` for details.

### 5. Launch the application

```bash
streamlit run app.py
```

The application should open in your browser.

## Reproducibility and Project Documentation

The repository includes supporting notebooks and documentation:

- `notebooks/`: Data preparation, model development, and experimentation.
- `docs/`: Detailed experiment evaluations and methodological notes.
- `data/README.md`: Dataset organization and handling.
- `models/README.md`: Model artifact descriptions and reproducibility considerations.

The notebooks document the experimental workflow, while the Streamlit application provides an interactive interface for exploring selected results.

## Limitations and Responsible Use

This project is an academic and experimental platform. Its outputs should be interpreted within the limitations of the underlying datasets and evaluation procedures.

In particular:

- The vegetable classifier recognizes only four predefined classes.
- Its reported test performance does not establish generalization to unrelated real-world images.
- Softmax scores are not calibrated confidence estimates.
- The deployed Tesla GRU forecast is experimental and should not be treated as investment advice.
- The evaluated GRU models did not outperform the naive persistence baseline overall.
- Financial risk estimates depend on historical observations and modelling assumptions.
- Statistical backtesting results do not guarantee future risk-model performance.

**This platform is not a financial advisory tool and should not be used as the sole basis for investment decisions.**

## Author

Developed by **Rose Ange BAPFUBUSA SIAPZE** as an academic Data Science and Deep Learning project.