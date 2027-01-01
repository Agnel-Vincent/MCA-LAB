import numpy as np

# 1. Represent Image & Reshape: Convert 1D pixel list into a 3x3 2D Matrix
pixels = np.array([50, 100, 150, 200, 220, 240, 30, 80, 120])
image = pixels.reshape(3, 3)
print("Reshaped Image Matrix (3x3):\n", image)

# 2. Slicing: Extract Region of Interest (ROI) - top-left 2x2 pixels
print("\nSliced Region (ROI):\n", image[0:2, 0:2])

# 3. Broadcasting: Adjust brightness by adding scalar +50 across all pixels
bright = np.clip(image + 50, 0, 255)
print("\nBrightness Adjusted (Broadcasting +50):\n", bright)

# 4. Matrix Multiplication: Transform image using a transformation matrix
transform_matrix = np.eye(3, dtype=int)
transformed = np.matmul(image, transform_matrix)
print("\nTransformed Image (Matrix Multiplication):\n", transformed)
