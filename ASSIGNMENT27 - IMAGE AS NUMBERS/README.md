# Image as Numbers

## Description
This assignment explains how a digital image is stored as numbers in a browser-based Streamlit app. The app loads an image, shows its shape, displays pixel values, separates the red, green, and blue channels, and explains each output clearly.

## Files
- `app.py` - Streamlit app for browser output
- `requirements.txt` - Required Python libraries
- `README.md` - Project explanation

## Technologies Used
- Python
- NumPy
- Pillow
- Streamlit

## Concepts Covered
- Image as a NumPy array
- Image shape: height, width, channels
- Pixel values
- RGB color channels
- `uint8` data type and the 0 to 255 range

## How to Run
1. Install dependencies:
   `py -3 -m pip install -r requirements.txt`

2. Run the app in the browser:
   `py -3 -m streamlit run app.py`

## Output Explanation
- `shape` tells the size of the image in the form `(height, width, channels)`.
- `pixel values` show the RGB numbers stored for each pixel.
- `channels` split the image into red, green, and blue number layers.
- `uint8` means every color value is stored as an integer from 0 to 255.

## Conclusion
Computers store images as rows and columns of pixels, and each pixel is represented by numbers.
