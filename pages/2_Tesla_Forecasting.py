"""Tesla stock forecasting interface."""

import streamlit as st
from src.ui.theme import apply_theme

st.set_page_config(
    page_title="AI Prediction Platform",
    page_icon="🤖",
    layout="wide",
)

apply_theme()

st.title("📈 Tesla Stock Forecasting")
st.caption("GRU-based time-series forecasting — module under development.")
st.write("This page will display historical TSLA prices and a 20-trading-day forecast.")
