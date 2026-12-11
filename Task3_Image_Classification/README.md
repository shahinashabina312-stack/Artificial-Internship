# AI Internship — Task 3: Image Classification Using a Pretrained Model (MobileNetV2)

## Project Overview

This project is a beginner-friendly **Image Classification Web Application** built with **Python**, **TensorFlow/Keras**, and **Streamlit**. Instead of training a deep learning model from scratch, the application uses **transfer learning / pretrained weights** via **MobileNetV2** (trained on the ImageNet dataset) to classify uploaded images into 1,000 everyday categories.

Users can upload a **JPG, JPEG, or PNG** image (or pick one of the included sample images), preview it, click **Predict**, and immediately view the predicted class label, confidence percentage, and top-3 predictions.

---

## Application Features

- **Home Page**: Clean project title, description, and an expandable beginner-friendly explanation of how MobileNetV2 works.
- **Image Upload & Sample Selector**: Upload `.jpg`, `.jpeg`, or `.png` images, or select from built-in test images in `sample_images/`.
- **Image Preview**: Automatically fixes EXIF phone camera orientation and displays the image cleanly before prediction.
- **Predict Button**: Runs inference on demand when the user clicks **Predict**.
- **Prediction Results**: Displays the top predicted class label, confidence percentage, a visual confidence progress bar, and the top-3 candidate predictions.
- **Error Handling**: Detects empty files, non-image files, or corrupted uploads gracefully with clear error messages instead of crashing.

---

## Technologies Used

- **Python 3**
- **TensorFlow / Keras** (`MobileNetV2`, `preprocess_input`, `decode_predictions`)
- **Streamlit** (Interactive web UI)
- **Pillow (PIL)** (Image validation, orientation correction, RGB conversion, resizing)
- **NumPy** (Converting images to numerical arrays for the neural network)

---

## Project Structure

```text
Task3_Image_Classification/
├── app.py                   # Main Streamlit web application
├── requirements.txt         # Python dependencies
├── README.md                # Documentation, code walkthrough, and project report
└── sample_images/           # Sample JPG/PNG images for immediate testing
    ├── coffee_mug.png
    ├── labrador_dog.jpg
    ├── sunflower.jpg
    └── tabby_cat.jpg
```

---

## Installation Instructions

1. **Navigate to the project folder:**

   ```bash
   cd Task3_Image_Classification
   ```

2. **Create and activate a virtual environment (recommended):**

   On Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install the required packages:**

   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run the Application

From inside the `Task3_Image_Classification` directory (with your virtual environment activated):

```bash
streamlit run app.py
```

Streamlit will start a local web server and open the app in your browser (typically at `http://localhost:8501`).

> **Note:** On the very first prediction, TensorFlow automatically downloads and caches the pretrained MobileNetV2 ImageNet weights (~14 MB) and class labels into your local `.keras/models/` directory. Subsequent predictions run instantaneously offline.

---

## How the Pretrained Model Works (Simple English)

1. **What is a Pretrained Model?**
   Training an image recognition AI from scratch requires millions of labeled photos and expensive GPUs running for days. A **pretrained model** has already completed that heavy training. We reuse its learned visual knowledge directly.
2. **What is MobileNetV2?**
   **MobileNetV2** is a fast, lightweight Convolutional Neural Network (CNN) created by Google. It was trained on **ImageNet**, a famous dataset containing over **1.4 million images** across **1,000 object categories** (animals, vehicles, food, household items, etc.).
3. **How It Sees an Image:**
   - **Early layers** detect simple edges, lines, and color gradients.
   - **Middle layers** combine edges into shapes and textures (like fur, leaves, or ceramic curves).
   - **Final layers** match those shapes against the 1,000 learned categories and output a probability score for each one.
4. **Why Preprocessing Matters:**
   MobileNetV2 expects every input image to be `224 x 224` pixels in RGB color format, with pixel values scaled from `[0, 255]` into `[-1, 1]`. Our `preprocess_image()` function applies these exact transformations so the model interprets the image accurately.

---

## Explanation of Important Code Sections (`app.py`)

| Function / Section | Purpose |
| --- | --- |
| `load_pretrained_model()` | Decorated with `@st.cache_resource` so `MobileNetV2(weights="imagenet")` is loaded into memory only once instead of reloading on every button click. |
| `list_sample_images()` | Scans the `sample_images/` folder for `.jpg`, `.jpeg`, and `.png` files so users can test the app right away. |
| `load_and_validate_image()` | Checks for empty files, verifies image headers using `Image.verify()`, fixes smartphone rotation via `ImageOps.exif_transpose()`, converts to `RGB`, and raises a friendly `ValueError` for invalid or corrupted uploads. |
| `preprocess_image()` | Resizes the PIL image to `224 x 224`, converts it to a `float32` NumPy array, adds a batch dimension (`(1, 224, 224, 3)`), and applies MobileNetV2's `preprocess_input()`. |
| `predict_image_class()` | Runs `model.predict()`, translates numeric class IDs into readable ImageNet labels with `decode_predictions(top=3)`, and converts probabilities to percentages. |
| `main()` | Builds the Streamlit interface: title, description, explainer, file uploader, sample selector, image preview, **Predict** button, and metric/progress display. |

---

## Example Predictions

Tested directly with the included images in `sample_images/`:

| Sample Image | Top-1 Predicted Label | Confidence | Top-3 Predictions |
| --- | --- | --- | --- |
| `coffee_mug.png` | **Espresso** | **51.02%** | 1. Espresso (51.02%), 2. Cup (18.73%), 3. Coffee Mug (8.28%) |
| `labrador_dog.jpg` | **Labrador Retriever** | **25.65%** | 1. Labrador Retriever (25.65%), 2. Saluki (7.17%), 3. Ibizan Hound (4.69%) |
| `sunflower.jpg` | **Daisy** | **89.15%** | 1. Daisy (89.15%), 2. Bee (0.83%), 3. Vase (0.65%) |
| `tabby_cat.jpg` | **Tiger Cat** | **53.04%** | 1. Tiger Cat (53.04%), 2. Egyptian Cat (24.33%), 3. Tabby (11.46%) |

*(Note: ImageNet has 1,000 fixed categories — for example, a red sunflower is matched to its closest flower category, `Daisy`, and a close-up mug of black coffee matches `Espresso` / `Cup` / `Coffee Mug`.)*

---

## Short Project Report (Task 3 Submission)

### 1. Objective
To design and deploy an interactive, beginner-friendly image classification web application using a pretrained deep learning model (**MobileNetV2**) in Python without training a neural network from scratch.

### 2. Problem Statement
Building and training an accurate computer vision model from scratch requires large datasets and heavy compute. For everyday object recognition tasks, leveraging pretrained models allows developers to achieve fast, reliable predictions on standard CPU hardware.

### 3. Methodology & System Pipeline
The application follows a four-stage inference pipeline:
1. **Input & Validation**: Users upload a JPG, JPEG, or PNG file (or pick a sample image). Pillow validates file integrity and converts the image to RGB.
2. **Preprocessing**: The image is resized to `224 x 224`, converted to a NumPy tensor of shape `(1, 224, 224, 3)`, and normalized via `preprocess_input()`.
3. **Inference**: Cached `MobileNetV2(weights="imagenet")` computes probability scores across 1,000 ImageNet classes.
4. **Post-processing & Display**: `decode_predictions()` extracts the top-3 classes, formats their names, and renders the primary label, confidence score, and progress bar in Streamlit.

### 4. Results & Verification
All four sample images were classified accurately within seconds on CPU, invalid/corrupted file uploads were cleanly caught with user-friendly error messages, and the Streamlit UI was verified end-to-end with zero runtime exceptions.

### 5. Conclusion
This project demonstrates how pretrained Convolutional Neural Networks such as MobileNetV2 can be combined with Pillow, NumPy, and Streamlit to build a practical, responsive AI web application with minimal code and strong reliability.
