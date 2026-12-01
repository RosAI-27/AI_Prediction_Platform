
"""NEXUS AI LAB — shared visual design system."""

import streamlit as st


def apply_theme():
    st.markdown(
        """
        <style>
        /* =========================================
           GLOBAL DESIGN
        ========================================= */

        .stApp {
            background:
                radial-gradient(ellipse at 15% 0%, #142B43 0%, transparent 38%),
                linear-gradient(135deg, #07111F 0%, #0B1929 55%, #101D31 100%);
            color: #EAF2F8;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #081321, #10243A);
            border-right: 1px solid rgba(116, 220, 214, 0.15);
        }

        [data-testid="stSidebar"] * {
            color: #EAF2F8;
        }

        .block-container {
            padding-top: 2.5rem;
            padding-bottom: 3rem;
            max-width: 1250px;
        }

        h1, h2, h3, h4, p, label {
            color: #EAF2F8;
        }

        [data-testid="stCaptionContainer"] {
            color: #91A6BB;
        }

        /* =========================================
           HERO
        ========================================= */

        .nx-hero {
            position: relative;
            overflow: hidden;
            padding: 2.8rem;
            margin-bottom: 2rem;
            border-radius: 24px;
            border: 1px solid rgba(124, 230, 213, 0.3);
            background:
                radial-gradient(circle at 85% 20%,
                    rgba(30, 210, 190, 0.28), transparent 35%),
                linear-gradient(120deg, #101C2C, #123D50, #087F8C);
            background-size: 200% 200%;
            animation: nxGradient 10s ease infinite;
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.25);
        }

        .nx-kicker {
            color: #83E6CE !important;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 3px;
            margin-bottom: 1rem;
        }

        .nx-hero h1 {
            color: #FFFFFF !important;
            font-size: clamp(2.2rem, 5vw, 3.3rem);
            font-weight: 800;
            line-height: 1.15;
            margin: 0;
        }

        .nx-hero p {
            color: #D4E7EE !important;
            font-size: 1.05rem;
            line-height: 1.8;
            max-width: 720px;
            margin-top: 1rem;
        }

        .nx-status {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            color: #A6F3DD;
            background: rgba(5, 20, 35, 0.55);
            border: 1px solid rgba(124, 230, 213, 0.3);
            border-radius: 30px;
            padding: 8px 14px;
            font-size: 0.73rem;
            font-weight: 800;
            letter-spacing: 1.2px;
            margin-bottom: 1.4rem;
        }

        .nx-dot {
            width: 8px;
            height: 8px;
            background: #59E6B5;
            border-radius: 50%;
            box-shadow: 0 0 12px #59E6B5;
            animation: nxPulse 1.8s infinite;
        }

        .nx-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 1.5rem;
        }

        .nx-tags span {
            color: #BDF8E9;
            background: rgba(5, 20, 35, 0.45);
            border: 1px solid rgba(124, 230, 213, 0.25);
            border-radius: 30px;
            padding: 8px 14px;
            font-size: 0.82rem;
        }

        /* =========================================
           SECTION LABELS
        ========================================= */

        .nx-section-label {
            color: #75DCCF !important;
            font-size: 0.76rem;
            font-weight: 800;
            letter-spacing: 2px;
            margin-bottom: 0.6rem;
        }

        .nx-muted {
            color: #91A6BB !important;
            line-height: 1.7;
        }

        /* =========================================
           CARDS
        ========================================= */

        .nx-card {
            background: linear-gradient(145deg, #14263B, #102033);
            border: 1px solid rgba(144, 178, 201, 0.16);
            border-radius: 18px;
            padding: 1.5rem;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.16);
            transition: transform 0.25s ease,
                        border-color 0.25s ease,
                        box-shadow 0.25s ease;
        }

        .nx-card:hover {
            transform: translateY(-4px);
            border-color: rgba(92, 222, 207, 0.48);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.25);
        }

        .nx-card h3 {
            color: #FFFFFF !important;
            margin: 0.65rem 0 0.55rem 0;
            font-size: 1.25rem;
        }

        .nx-card p {
            color: #B8CAD8 !important;
            line-height: 1.7;
            min-height: 4.8rem;
        }

        .nx-card strong {
            color: #83E6CE !important;
            font-size: 0.86rem;
            font-weight: 700;
        }

        .nx-feature-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 3rem;
            height: 3rem;
            border-radius: 14px;
            background: rgba(53, 189, 176, 0.13);
            border: 1px solid rgba(124, 230, 213, 0.24);
            font-size: 1.55rem;
        }

        .nx-result {
            background:
                radial-gradient(circle at 100% 0%,
                    rgba(25, 174, 165, 0.2), transparent 45%),
                linear-gradient(145deg, #142F43, #102033);
            border: 1px solid rgba(104, 226, 210, 0.35);
            border-radius: 20px;
            padding: 1.7rem;
            animation: nxFadeUp 0.7s ease both;
        }

        .nx-result-name {
            color: #FFFFFF !important;
            font-size: 2rem;
            font-weight: 800;
            margin-top: 0.5rem;
        }

        .nx-score {
            color: #7CE6D5 !important;
            font-size: 2.5rem;
            font-weight: 800;
        }


        
        /* =========================================
        FILE UPLOADER — VISIBILITY FIX
        ========================================= */

        div[data-testid="stFileUploader"] {
            background: transparent !important;
            border: none !important;
            padding: 0 !important;
        }

        /* Upload dropzone */
        div[data-testid="stFileUploaderDropzone"] {
            background: #14263B !important;
            border: 2px dashed #35BDB0 !important;
            border-radius: 18px !important;
            padding: 1.5rem !important;
        }

        /* All text inside upload area */
        div[data-testid="stFileUploaderDropzone"] p,
        div[data-testid="stFileUploaderDropzone"] span,
        div[data-testid="stFileUploaderDropzone"] small,
        div[data-testid="stFileUploaderDropzone"] label,
        div[data-testid="stFileUploaderDropzone"] div {
            color: #EAF2F8 !important;
        }

        /* Browse files button */
        div[data-testid="stFileUploaderDropzone"] button {
            background-color: #35BDB0 !important;
            color: #0B1726 !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            opacity: 1 !important;
        }

        div[data-testid="stFileUploaderDropzone"] button:hover {
            background-color: #61E2CB !important;
            color: #07111F !important;
        }

        div[data-testid="stFileUploaderDropzone"] button p,
        div[data-testid="stFileUploaderDropzone"] button span {
            color: #0B1726 !important;
        }
        
        /* File size information */
        div[data-testid="stFileUploaderDropzoneInstructions"] {
            color: #B8CAD8 !important;
        }

        /* Uploaded file display */
        div[data-testid="stFileUploaderFile"] {
            background: #14263B !important;
            border: 1px solid #35BDB0 !important;
            border-radius: 12px !important;
        }

        div[data-testid="stFileUploaderFile"] * {
            color: #EAF2F8 !important;
        }


        /* =========================================
           BUTTONS
        ========================================= */

        div.stButton > button {
            background: linear-gradient(100deg, #087F8C, #16A6A0);
            color: #FFFFFF;
            border: none;
            border-radius: 11px;
            padding: 0.65rem 1.4rem;
            font-weight: 750;
            transition: all 0.25s ease;
        }

        div.stButton > button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 22px rgba(22, 166, 160, 0.3);
            color: #FFFFFF;
            border: none;
        }

        /* =========================================
           METRICS AND PROGRESS
        ========================================= */

        div[data-testid="stMetric"] {
            background: #14263B;
            border: 1px solid rgba(144, 178, 201, 0.16);
            border-radius: 14px;
            padding: 1rem;
        }

        div[data-testid="stMetric"] label {
            color: #A9BDCD;
        }

        div[data-testid="stMetricValue"] {
            color: #7CE6D5;
        }

        div[data-testid="stProgress"] > div {
            background: #263D50;
        }

        div[data-testid="stProgress"] div[role="progressbar"] {
            background: linear-gradient(90deg, #087F8C, #61E2CB);
        }

        /* =========================================
           ANIMATIONS
        ========================================= */

        @keyframes nxGradient {
            0%, 100% {
                background-position: 0% 50%;
            }
            50% {
                background-position: 100% 50%;
            }
        }

        @keyframes nxFadeUp {
            from {
                opacity: 0;
                transform: translateY(18px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes nxPulse {
            0%, 100% {
                opacity: 1;
            }
            50% {
                opacity: 0.35;
            }
        }

        /* =========================================
           ACCESSIBILITY
        ========================================= */

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                transition-duration: 0.01ms !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True,
    )
