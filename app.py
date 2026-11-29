
"""Main entry point for AI Prediction Platform."""

from pathlib import Path

import streamlit as st

from src.ui.theme import apply_theme


ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="AI Prediction Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

# Hero
st.markdown(
    """
    <div class="hero fade-in">
        <div class="hero-label">WELCOME TO THE AI LAB</div>
        <h1>Intelligence.<br>Beyond Prediction.</h1>
        <p>
            Explore machine learning through interactive computer vision
            and time-series forecasting experiments.
        </p>
        <div>🧠 Deep Learning &nbsp; ✨ AI Applications &nbsp; 📊 Analytics</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Project overview
st.markdown("## 🚀 Explore the platform")
st.caption("Choose an experiment to start exploring.")

left, right = st.columns(2, gap="large")

with left:
    st.markdown(
        """
        <div class="feature-card fade-in">
            <div class="feature-icon">🥦</div>
            <h3>Vision Studio</h3>
            <p>
                Identify vegetables from images using a trained
                MobileNetV2 deep-learning classifier.
            </p>
            <strong>4 vegetable categories · Computer Vision</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.page_link(
        "pages/1_Vegetable_Classification.py",
        label="Open Vision Studio",
        icon=":material/center_focus_strong:",
    )

with right:
    st.markdown(
        """
        <div class="feature-card fade-in">
            <div class="feature-icon">📈</div>
            <h3>Forecast Lab</h3>
            <p>
                Explore Tesla stock-price forecasting with a
                GRU-based time-series model.
            </p>
            <strong>20 trading days · Time Series</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.page_link(
        "pages/2_Tesla_Forecasting.py",
        label="Open Forecast Lab",
        icon=":material/show_chart:",
    )

# Visual research section
st.markdown("---")
st.markdown("## 🖼️ Inside the experiments")

figure_path = (
    ROOT
    / "reports"
    / "figures"
    / "image_classification"
    / "class_samples.png"
)

if figure_path.exists():
    st.image(
        str(figure_path),
        caption="Sample images from the four vegetable classes used in our experiment.",
        width="stretch",
    )
else:
    st.info("Experiment sample image is not available yet.")

# Footer
st.markdown(
    """
    <div style="
        text-align:center;
        padding: 2rem 0 1rem 0;
        color:#718096;
        font-size:0.85rem;
    ">
        Built with Python, TensorFlow and Streamlit<br>
        AI Prediction Platform · Academic Deep Learning Project
    </div>
    """,
    unsafe_allow_html=True,
)
