
"""NEXUS AI LAB — Vegetable Vision Studio."""

from pathlib import Path
import sys
import hashlib
from io import BytesIO

import pandas as pd
import streamlit as st
from PIL import Image


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Vision Studio | PROJECT AI LAB",
    page_icon="🥬",
    layout="wide",
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# Project imports
from src.ui.theme import apply_theme
from src.image_classification.inference import (
    load_classifier,
    load_class_names,
    predict_image,
)

apply_theme()


# ==================================================
# 2. MODEL LOADING
# ==================================================

@st.cache_resource
def get_model():
    """Load and cache the trained classifier."""
    return load_classifier()


# ==================================================
# 3. HERO SECTION
# ==================================================

st.html("""
<div class="nx-hero">

    <div class="nx-status">
        <span class="nx-dot"></span>
        VISION SYSTEM ONLINE
    </div>

    <div class="nx-kicker">
        NEXUS AI LAB / COMPUTER VISION
    </div>

    <h1>Vision Studio 🥬</h1>

    <p>
        Transform images into insights.
        Discover our AI-powered vegetable recognition system,
        built with MobileNetV2 and deep learning.
    </p>

    <div class="nx-tags">
        <span>🧠 Deep Learning</span>
        <span>📸 Image Recognition</span>
        <span>⚡ MobileNetV2</span>
    </div>

</div>
""")


# ==================================================
# 4. UPLOAD SECTION
# ==================================================

st.html("""
<div class="nx-section-label">
    01 / IMAGE ANALYSIS
</div>
""")

st.subheader("Upload your image")

st.markdown(
    """
    <p class="nx-muted">
        Choose an image from one of our four supported categories:
        Bean, Bitter Gourd, Bottle Gourd or Brinjal.
    </p>
    """,
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader(
    "Drop your vegetable image here",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG and PNG.",
    key="vegetable_uploader",
)


# ==================================================
# 5. INITIAL PAGE STATE
# ==================================================

sample_path = (
    PROJECT_ROOT
    / "reports"
    / "figures"
    / "image_classification"
    / "classification_result.png"
)


# ==================================================
# 6. EMPTY STATE
# ==================================================

if uploaded_file is None:

    st.markdown(
        """
        <div class="nx-card">
            <div class="nx-section-label">MODEL OVERVIEW</div>
            <h3>Four categories. One intelligent classifier.</h3>
            <p class="nx-muted">
                This experiment uses MobileNetV2 transfer learning
                to recognize four vegetable categories from images.
                Upload a picture to explore the model's prediction.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if sample_path.exists():

        st.markdown("### 🖼️ Explore the dataset")

        st.image(
            str(sample_path),
            caption="Examples from the four vegetable categories.",
            use_container_width=True,
        )

    st.info("Upload an image above to begin your analysis.")


# ==================================================
# 7. IMAGE PROCESSING
# ==================================================

else:

    try:

        image_bytes = uploaded_file.getvalue()

        image_id = hashlib.sha256(image_bytes).hexdigest()

        image = Image.open(
            BytesIO(image_bytes)
        ).convert("RGB")

        # Reset the previous result if the image changes.
        if st.session_state.get("last_image_id") != image_id:

            st.session_state["last_image_id"] = image_id

            st.session_state["classification_result"] = None

        # Two-column workspace
        left_column, right_column = st.columns(
            [1, 1],
            gap="large",
        )

        # ------------------------------------------
        # LEFT: INPUT IMAGE
        # ------------------------------------------

        with left_column:

            st.html("""
            <div class="nx-section-label">
                02 / INPUT IMAGE
            </div>
            """)

            st.subheader("Your uploaded image")

            st.image(
                image,
                caption=uploaded_file.name,
                use_container_width=True,
            )

            st.caption(
                f"Dimensions: {image.width} × {image.height} pixels"
            )

            classify_clicked = st.button(
                "✨ Analyze image",
                type="primary",
                use_container_width=True,
            )

        # ------------------------------------------
        # RUN CLASSIFICATION
        # ------------------------------------------

        if classify_clicked:

            with st.spinner("🧠 Analyzing your image..."):

                model = get_model()

                class_names = load_class_names()

                predictions = predict_image(
                    model,
                    image,
                )

                predicted_index = int(
                    predictions.argmax()
                )

                predicted_class = class_names[predicted_index]

                predicted_score = float(
                    predictions[predicted_index]
                )

                st.session_state["classification_result"] = {
                    "image_id": image_id,
                    "class_names": class_names,
                    "predictions": predictions.tolist(),
                    "predicted_class": predicted_class,
                    "predicted_score": predicted_score,
                }

        # ------------------------------------------
        # RIGHT: PREDICTION RESULTS
        # ------------------------------------------

        with right_column:

            st.html("""
            <div class="nx-section-label">
                03 / ANALYSIS OUTPUT
            </div>
            """)

            st.subheader("Prediction results")

            result = st.session_state.get(
                "classification_result"
            )

            if result is not None and result["image_id"] == image_id:

                predicted_name = (
                    result["predicted_class"].replace("_", " ")
                )

                predicted_score = result["predicted_score"]

                st.html(f"""
                <div class="nx-result">

                    <div class="nx-section-label">
                        ✨ MOST LIKELY CLASS
                    </div>

                    <div class="nx-result-name">
                        {predicted_name}
                    </div>

                    <p class="nx-muted">
                        The model assigned this class
                        the highest softmax score.
                    </p>

                    <div class="nx-score">
                        {predicted_score:.2%}
                    </div>

                    <p class="nx-muted">
                        Highest class score
                    </p>

                </div>
                """)

                st.markdown("#### 📊 Class probability distribution")

                results = pd.DataFrame({
                    "Vegetable": result["class_names"],
                    "Probability": result["predictions"],
                }).sort_values(
                    "Probability",
                    ascending=False,
                )

                for _, row in results.iterrows():

                    label = row["Vegetable"].replace("_", " ")

                    probability = float(row["Probability"])

                    st.markdown(
                        f"**{label}** · {probability:.2%}"
                    )

                    st.progress(probability)

                st.caption(
                    "Softmax scores are not calibrated estimates "
                    "of real-world prediction confidence."
                )

                st.markdown(
                    """
                    <div class="nx-card">
                        <strong>💡 Model limitation</strong>
                        <p class="nx-muted">
                            This classifier recognizes only four
                            vegetable categories. An unrelated image
                            may still be assigned to one of these classes.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            else:

                st.markdown(
                    """
                    <div class="nx-card">
                        <h3>🔍 Awaiting image analysis</h3>
                        <p class="nx-muted">
                            Your prediction will appear here
                            after you click Analyze image.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    except Exception as error:

        st.error(
            f"Unable to process this image: {error}"
        )


# ==================================================
# 8. FOOTER
# ==================================================

st.markdown("---")

st.html("""
<div style="
    text-align: center;
    color: #71899E;
    padding: 1rem;
">
    <strong>PROJECT AI LAB</strong> · COMPUTER VISION EXPERIMENT
    <br>
    <span style="font-size: 0.8rem;">
        Powered by TensorFlow · MobileNetV2 · Streamlit
    </span>
</div>
""")
