import cv2
import numpy as np
import pyautogui
import time
import argparse

def process_image(image_path):
    # Read the image
    img = cv2.imread(image_path)
    # Convert to gray scale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Invert the gray image
    inverted_img = 255 - gray_img
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(inverted_img, (21, 21), 0)
    # Invert again
    inverted_blurred = 255 - blurred
    # Create the pencil sketch
    sketch = cv2.divide(gray_img, inverted_blurred, scale=256.0)
    return sketch

def draw_sketch(sketch):
    # Get the dimensions of the sketch
    height, width = sketch.shape
    # Convert sketch to a format compatible with pyautogui
    sketch = cv2.resize(sketch, (width*3, height*3))  # Resize for better cursor accuracy
    sketch = cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)

    # Move the mouse to the starting position (top-left corner of the sketch)
    pyautogui.moveTo(0, 0)
    time.sleep(1)  # Allow a delay before starting to draw

    for y in range(height):
        for x in range(width):
            # Check if the pixel is white
            if sketch[y, x][0] < 255:  # A simple threshold to control the drawing.
                pyautogui.moveTo(x * 3, y * 3)  # Adjust for the resize
                pyautogui.click()  # Draw the pixel
                time.sleep(0.01)  # Add a slight delay for realistic drawing

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert an image to an automated drawing.")
    parser.add_argument("image_path", help="Path to the input image.")
    args = parser.parse_args()

    sketch = process_image(args.image_path)
    draw_sketch(sketch)