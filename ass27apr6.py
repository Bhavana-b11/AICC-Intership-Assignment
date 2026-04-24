# Assignment: Image as Numbers
# Date: 06/04/2026

import cv2
import numpy as np

# Step 1: Load an image (replace 'sample.jpg' with your file)
image = cv2.imread("sample.png")

# Step 2: Print shape
print("Image Shape:", image,np.shape)   # (rows, cols, channels)

# Step 3: Print pixel values
print("\nPixel value at (0,0):", image[0,0])  # top-left corner pixel

# Step 4: Separate channels
blue_channel = image[:,:,0]
green_channel = image[:,:,1]
red_channel = image[:,:,2]

print("\nBlue channel shape:", blue_channel.shape)
print("Green channel shape:", green_channel.shape)
print("Red channel shape:", red_channel.shape)

# Step 5: Show a few pixel values
print("\nFirst 5 pixel values in row 0:")
print(image[0,:5])
