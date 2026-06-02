'''
py -m streamlit run app.py

Assignment (08/04/2026)  
Assignment Name: Image Filter Lab  
Description: Use OpenCV to grayscale, blur, detect edges and show before/after.
'''

import cv2
import numpy as np
from PIL import Image
import streamlit as st


st.set_page_config(page_title="Image Filter Lab", page_icon="Image", layout="wide")

st.title("Image Filter Lab")
st.write("Upload an image, choose a filter, and see the before and after result in the browser.")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"],
)

if uploaded_file is not None:
    original_image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(original_image)
    image_bgr = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)

    filter_option = st.selectbox(
        "Choose a filter",
        ["Grayscale", "Blur", "Edge Detection"],
    )

    if filter_option == "Grayscale":
        filtered_image = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
        explanation = "Grayscale removes color information and keeps only brightness values."
    elif filter_option == "Blur":
        filtered_image = cv2.GaussianBlur(image_bgr, (15, 15), 0)
        filtered_image = cv2.cvtColor(filtered_image, cv2.COLOR_BGR2RGB)
        explanation = "Blur smooths the image and reduces sharp details and noise."
    else:
        gray_image = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
        filtered_image = cv2.Canny(gray_image, 100, 200)
        explanation = "Edge detection highlights the boundaries and outlines inside the image."

    st.subheader("Filter Output")
    col1, col2 = st.columns(2)

    with col1:
        st.write("Original Image")
        st.image(original_image, caption=f"File: {uploaded_file.name}", use_container_width=True)

    with col2:
        st.write(f"Filtered Image - {filter_option}")
        st.image(filtered_image, clamp=filter_option != "Blur", use_container_width=True)

    st.subheader("Explanation")
    st.write(f"Selected filter: {filter_option}")
    st.write(explanation)

    st.subheader("Image Details")
    details_col1, details_col2, details_col3 = st.columns(3)
    details_col1.metric("Height", image_array.shape[0])
    details_col2.metric("Width", image_array.shape[1])
    details_col3.metric("Channels", image_array.shape[2])
else:
    st.info("Upload an image to apply grayscale, blur, or edge detection.")
