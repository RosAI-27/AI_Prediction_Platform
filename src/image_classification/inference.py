
"""Inference utilities for vegetable image classification."""

import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input


IMAGE_SIZE = (224, 224)

MODEL_PATH = (
    Path(__file__).resolve().parents[2]
    / "models"
    / "best_vegetable_mobilenetv2.keras"
)

CLASS_NAMES_PATH = Path(__file__).with_name("class_names.json")


def load_classifier():
    """Load the selected MobileNetV2 classifier."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Classifier model not found: {MODEL_PATH}"
        )

    model = tf.keras.models.load_model(
        MODEL_PATH,
        custom_objects={"preprocess_input": preprocess_input},
        compile=False,
    )

    return model


def load_class_names():
    """Load class names in their training index order."""
    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            f"Class mapping not found: {CLASS_NAMES_PATH}"
        )

    with open(CLASS_NAMES_PATH, encoding="utf-8") as file:
        mapping = json.load(file)

    return [mapping[str(i)] for i in range(len(mapping))]


def predict_image(model, image):
    """Predict the vegetable class for a PIL image."""
    image = image.convert("RGB")
    image = image.resize(IMAGE_SIZE)

    image_array = np.asarray(image, dtype=np.float32)
    image_batch = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_batch, verbose=0)[0]

    if predictions.shape != (4,):
        raise ValueError(
            f"Expected four class outputs, received {predictions.shape}"
        )

    if not np.all(np.isfinite(predictions)):
        raise ValueError("Model returned invalid prediction values.")

    if not np.isclose(predictions.sum(), 1.0, atol=1e-4):
        raise ValueError(
            "Model outputs do not sum to 1. "
            "Check the model's output activation."
        )

    return predictions
