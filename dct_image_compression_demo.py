import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy.fftpack import dct, idct

# -----------------------------
# Helper functions
# -----------------------------

def dct2(block):
    """Apply 2D Discrete Cosine Transform"""
    return dct(dct(block.T, norm='ortho').T, norm='ortho')

def idct2(block):
    """Apply Inverse 2D Discrete Cosine Transform"""
    return idct(idct(block.T, norm='ortho').T, norm='ortho')

# -----------------------------
# Load and preprocess image
# -----------------------------

image = cv2.imread("sample.jpg", cv2.IMREAD_GRAYSCALE)

# Resize image to make dimensions divisible by 8
h, w = image.shape
image = image[:h - h % 8, :w - w % 8]

# Convert to float
image = np.float32(image)

# -----------------------------
# Define JPEG-like quantization matrix
# -----------------------------

Q = np.array([
    [16,11,10,16,24,40,51,61],
    [12,12,14,19,26,58,60,55],
    [14,13,16,24,40,57,69,56],
    [14,17,22,29,51,87,80,62],
    [18,22,37,56,68,109,103,77],
    [24,35,55,64,81,104,113,92],
    [49,64,78,87,103,121,120,101],
    [72,92,95,98,112,100,103,99]
])

# -----------------------------
# Apply block-wise DCT and quantization
# -----------------------------

compressed = np.zeros_like(image)

for i in range(0, image.shape[0], 8):
    for j in range(0, image.shape[1], 8):

        block = image[i:i+8, j:j+8]

        # Apply DCT
        dct_block = dct2(block)

        # Quantization (compression step)
        quantized = np.round(dct_block / Q)

        # Dequantization
        dequantized = quantized * Q

        # Apply inverse DCT
        reconstructed = idct2(dequantized)

        compressed[i:i+8, j:j+8] = reconstructed

# Clip values to valid pixel range
compressed = np.clip(compressed, 0, 255)

# -----------------------------
# Display results
# -----------------------------

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap='gray')
plt.title("Original Image")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(compressed, cmap='gray')
plt.title("DCT Compressed Image")
plt.axis('off')

plt.show()
