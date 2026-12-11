"""Image Classification Web App using Pretrained MobileNetV2 and Streamlit.

Built for AI Internship Task 3:
- Loads a pretrained MobileNetV2 model (ImageNet weights, no training from scratch)
- Accepts JPG, JPEG, and PNG image uploads (plus built-in sample images)
- Validates and preprocesses images for MobileNetV2 (224x224 RGB)
- Displays the predicted class label and confidence percentage
"""

import os
import numpy as np
import streamlit as st
from PIL import Image, ImageOps, UnidentifiedImageError
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    decode_predictions,
    preprocess_input,
)

# MobileNetV2 expects 224x224 RGB images
IMAGE_SIZE = (224, 224)
SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png")
SAMPLE_IMAGES_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "sample_images"
)


@st.cache_resource
def load_pretrained_model():
    """Load MobileNetV2 with pretrained ImageNet weights and cache it in memory."""
    return MobileNetV2(weights="imagenet")


def list_sample_images():
    """Return sorted sample image filenames from the sample_images directory."""
    if not os.path.isdir(SAMPLE_IMAGES_DIR):
        return []
    return sorted(
        filename
        for filename in os.listdir(SAMPLE_IMAGES_DIR)
        if filename.lower().endswith(SUPPORTED_EXTENSIONS)
    )


def load_and_validate_image(image_source):
    """Open and validate an uploaded image or file path, returning an RGB PIL Image."""
    if hasattr(image_source, "size") and image_source.size == 0:
        raise ValueError("The uploaded file is empty. Please upload a valid image.")

    try:
        # Step 1: Verify file header and structure without decoding full pixels
        with Image.open(image_source) as img:
            img.verify()

        # Rewind stream for uploaded files before reopening for pixel decoding
        if hasattr(image_source, "seek"):
            image_source.seek(0)

        # Step 2: Reopen, apply EXIF orientation, and convert to 3-channel RGB
        with Image.open(image_source) as img:
            img = ImageOps.exif_transpose(img)
            return img.convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise ValueError(
            "Invalid or corrupted image file. Please upload a valid JPG, JPEG, or PNG image."
        ) from exc


def preprocess_image(image: Image.Image) -> np.ndarray:
    """Resize an RGB image to 224x224 and scale pixel values for MobileNetV2."""
    resized_image = image.resize(IMAGE_SIZE)
    image_array = np.asarray(resized_image, dtype=np.float32)
    batched_array = np.expand_dims(image_array, axis=0)
    return preprocess_input(batched_array)


def predict_image_class(model, image: Image.Image, top_k: int = 3):
    """Predict the top-K ImageNet classes and return (formatted_label, confidence_pct)."""
    processed_input = preprocess_image(image)
    raw_predictions = model.predict(processed_input, verbose=0)
    decoded = decode_predictions(raw_predictions, top=top_k)[0]
    return [
        (label.replace("_", " ").title(), float(score) * 100.0)
        for (_, label, score) in decoded
    ]


def render_how_it_works():
    """Display a beginner-friendly explanation of MobileNetV2 and transfer learning."""
    with st.expander("How does the pretrained MobileNetV2 model work?"):
        st.markdown(
            """
            1. **Pretrained Knowledge (Transfer Learning):** Instead of training a neural network from scratch, this app uses **MobileNetV2**, a lightweight Convolutional Neural Network (CNN) already trained on **ImageNet** (over 1.4 million images across 1,000 everyday categories).
            2. **Image Preparation:** Your image is converted to RGB, resized to **224 x 224 pixels**, and its pixel values are scaled from `0..255` to `-1..1` so they match what MobileNetV2 saw during training.
            3. **Feature Extraction & Classification:** Early layers detect simple edges and colors, middle layers recognize shapes and textures, and the final layers compute probabilities for all 1,000 ImageNet classes.
            4. **Decoding Results:** We pick the category with the highest probability and display both the predicted label and its confidence percentage.
            """
        )


def main():
    """Run the Streamlit image classification user interface."""
    st.set_page_config(
        page_title="Image Classification | MobileNetV2",
        page_icon="🖼️",
        layout="centered",
    )

    st.title("🖼️ Image Classification Using MobileNetV2")
    st.write(
        "Upload a **JPG, JPEG, or PNG** image (or pick a built-in sample image) "
        "to classify its contents using a pretrained **MobileNetV2** deep learning model."
    )

    render_how_it_works()

    # Image upload widget
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG, PNG",
    )

    # Optional sample image selector for quick testing
    sample_files = list_sample_images()
    selected_sample = "None"
    if sample_files:
        selected_sample = st.selectbox(
            "Or select a sample image to test:",
            options=["None"] + sample_files,
            help="Ignored when an image is uploaded above.",
        )

    # Determine active image source (uploaded file takes priority)
    image_source = None
    image_caption = ""
    if uploaded_file is not None:
        image_source = uploaded_file
        image_caption = f"Uploaded Image: {uploaded_file.name}"
    elif selected_sample != "None":
        image_source = os.path.join(SAMPLE_IMAGES_DIR, selected_sample)
        image_caption = f"Sample Image: {selected_sample}"

    if image_source is None:
        st.info("Upload an image or choose a sample image above to get started.")
        return

    # Validate and preview the image
    try:
        image = load_and_validate_image(image_source)
    except ValueError as err:
        st.error(str(err))
        return

    st.subheader("Image Preview")
    st.image(image, caption=image_caption, width="stretch")

    # Run prediction when the user clicks the Predict button
    if st.button("Predict", type="primary"):
        with st.spinner("Loading model and analyzing image..."):
            try:
                model = load_pretrained_model()
                results = predict_image_class(model, image, top_k=3)
            except Exception as exc:
                st.error(f"Prediction failed: {exc}")
                return

        top_label, top_confidence = results[0]

        st.subheader("Prediction Result")
        col1, col2 = st.columns(2)
        col1.metric("Predicted Class", top_label)
        col2.metric("Confidence", f"{top_confidence:.2f}%")
        st.progress(min(max(int(round(top_confidence)), 0), 100))

        st.markdown("**Top 3 Predictions:**")
        for rank, (label, confidence) in enumerate(results, start=1):
            st.write(f"{rank}. **{label}** — {confidence:.2f}%")


if __name__ == "__main__":
    main()
