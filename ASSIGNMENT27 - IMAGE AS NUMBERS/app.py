'''
py -m streamlit run app.py

Assignment (06/04/2026)  
Assignment Name: Image as Numbers  
Description: Load an image, print shape, pixel values, channels, and explain them.
'''

import numpy as np
from PIL import Image
import streamlit as st


def format_array(array: np.ndarray) -> str:
    return np.array2string(array, separator=", ", threshold=4000)


st.set_page_config(page_title="Image as Numbers", page_icon="Image", layout="wide")

st.title("Image as Numbers")
st.write(
    "This assignment shows how a computer stores an image as a NumPy array of numbers."
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"],
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(image)

    height, width, channels = image_array.shape
    red_channel = image_array[:, :, 0]
    green_channel = image_array[:, :, 1]
    blue_channel = image_array[:, :, 2]
    top_left_pixel = image_array[0, 0]

    st.subheader("Loaded Image")
    st.image(
        image,
        caption=f"Image file: {uploaded_file.name}",
        use_container_width=True,
    )

    st.subheader("Quick Details")
    col1, col2, col3 = st.columns(3)
    col1.metric("Height", height)
    col2.metric("Width", width)
    col3.metric("Channels", channels)
    st.write(
        f"The shape is {image_array.shape}, which means the image has {height} rows "
        f"(height), {width} columns (width), and {channels} color channels."
    )

    st.subheader("Full Image Array")
    st.code(format_array(image_array), language="text")
    st.write(
        "Every pixel is stored as numbers. For RGB images, each pixel has 3 values: "
        "red, green, and blue."
    )

    st.subheader("Example Pixel Value")
    st.write(f"Top-left pixel at row 0, column 0: `{top_left_pixel.tolist()}`")
    st.write(
        f"The selected pixel value is {top_left_pixel.tolist()}. In an RGB image, "
        "the three numbers represent red, green, and blue intensity from 0 to 255."
    )

    st.subheader("Color Channels")
    red_col, green_col, blue_col = st.columns(3)

    red_col.write("Red channel")
    red_col.code(format_array(red_channel), language="text")

    green_col.write("Green channel")
    green_col.code(format_array(green_channel), language="text")

    blue_col.write("Blue channel")
    blue_col.code(format_array(blue_channel), language="text")

    st.write(
        "Each channel is one color layer. The red channel stores only red intensity, "
        "the green channel stores only green intensity, and the blue channel stores "
        "only blue intensity."
    )

    st.subheader("Simple Explanation")
    st.write(
        "An image is like a table of pixels. Each pixel contains numbers, and those "
        "numbers tell the computer how much red, green, and blue should appear at that spot."
    )
    st.write(
        f"The data type of this image is `{image_array.dtype}`, which means each "
        "color value is stored between 0 and 255."
    )
else:
    st.info("Upload an image to see its shape, pixel values, and RGB channels.")
