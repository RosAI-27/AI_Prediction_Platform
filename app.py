
import streamlit as st


# ---------------------------------------------------------
# APPLICATION CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="PROJECT AI LAB | AI PredictionPlatform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# PAGE DEFINITIONS
# ---------------------------------------------------------

pages = {
    "WORKSPACE": [
        st.Page(
            "pages/0_Lab_Overview.py",
            title="Lab Overview",
            icon=":material/home:",
            default=True,
        ),
        st.Page(
            "pages/1_Vision_Studio.py",
            title="Vision Studio",
            icon=":material/center_focus_strong:",
        ),
        st.Page(
            "pages/2_Forecast_Lab.py",
            title="Forecast Lab",
            icon=":material/show_chart:",
        ),
    ],
    "RESEARCH & ANALYTICS": [
        st.Page(
            "pages/3_Model_Arena.py",
            title="Model Arena",
            icon=":material/science:",
                ),
        st.Page(
            "pages/4_Market_Risk.py",
            title="Market Risk",
            icon=":material/shield:",
                ),
        st.Page(
            "pages/5_Research_Methodology.py",
            title="Research & Methodology",
            icon=":material/menu_book:",
        ),
    ],
}


# ---------------------------------------------------------
# NAVIGATION
# ---------------------------------------------------------

current_page = st.navigation(
    pages,
    position="sidebar",
)

current_page.run()
