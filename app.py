"""
Flask Web Application for DCT Image Compression Demo
Visual Media Course Project

This application provides an interactive interface for demonstrating
JPEG-style DCT image compression with adjustable quality settings.
"""

from flask import Flask, render_template, request, send_file, jsonify
import cv2
import numpy as np
import os
from scipy.fftpack import dct, idct
import io
import base64
from PIL import Image

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['STATIC_FOLDER'] = 'static'

# Ensure required folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['STATIC_FOLDER'], exist_ok=True)

# -----------------------------
# DCT Helper Functions
# -----------------------------

def dct2(block):
    """
    Apply 2D Discrete Cosine Transform
    
    Args:
        block: 8x8 numpy array
    Returns:
        DCT coefficients as 8x8 numpy array
    """
    return dct(dct(block.T, norm='ortho').T, norm='ortho')


def idct2(block):
    """
    Apply Inverse 2D Discrete Cosine Transform
    
    Args:
        block: 8x8 numpy array of DCT coefficients
    Returns:
        Reconstructed 8x8 block
    """
    return idct(idct(block.T, norm='ortho').T, norm='ortho')


def get_quantization_matrix(quality_factor=50):
    """
    Generate JPEG-style quantization matrix based on quality factor
    
    Args:
        quality_factor: Integer 1-100 (higher = better quality, less compression)
    Returns:
        8x8 quantization matrix
    """
    # Standard JPEG quantization matrix
    Q_base = np.array([
        [16, 11, 10, 16, 24, 40, 51, 61],
        [12, 12, 14, 19, 26, 58, 60, 55],
        [14, 13, 16, 24, 40, 57, 69, 56],
        [14, 17, 22, 29, 51, 87, 80, 62],
        [18, 22, 37, 56, 68, 109, 103, 77],
        [24, 35, 55, 64, 81, 104, 113, 92],
        [49, 64, 78, 87, 103, 121, 120, 101],
        [72, 92, 95, 98, 112, 100, 103, 99]
    ])
    
    # Scale quantization matrix based on quality
    if quality_factor < 50:
        scale = 5000 / quality_factor
    else:
        scale = 200 - 2 * quality_factor
    
    Q = np.floor((Q_base * scale + 50) / 100)
    Q[Q < 1] = 1
    
    return Q


def compress_image(image, quality_factor=50):
    """
    Apply DCT-based compression to grayscale image
    
    Args:
        image: Grayscale image as numpy array
        quality_factor: Compression quality (1-100)
    Returns:
        Compressed image, PSNR value, compression ratio
    """
    # Ensure image dimensions are divisible by 8
    h, w = image.shape
    image = image[:h - h % 8, :w - w % 8]
    
    # Convert to float
    image_float = np.float32(image)
    
    # Get quantization matrix
    Q = get_quantization_matrix(quality_factor)
    
    # Apply block-wise DCT and quantization
    compressed = np.zeros_like(image_float)
    total_coefficients = 0
    non_zero_coefficients = 0
    
    for i in range(0, image_float.shape[0], 8):
        for j in range(0, image_float.shape[1], 8):
            # Extract 8x8 block
            block = image_float[i:i+8, j:j+8]
            
            # Apply DCT
            dct_block = dct2(block)
            
            # Quantization (compression step)
            quantized = np.round(dct_block / Q)
            
            # Count non-zero coefficients for compression ratio
            total_coefficients += 64
            non_zero_coefficients += np.count_nonzero(quantized)
            
            # Dequantization
            dequantized = quantized * Q
            
            # Apply inverse DCT
            reconstructed = idct2(dequantized)
            
            compressed[i:i+8, j:j+8] = reconstructed
    
    # Clip values to valid pixel range
    compressed = np.clip(compressed, 0, 255)
    
    # Calculate PSNR (Peak Signal-to-Noise Ratio)
    mse = np.mean((image_float - compressed) ** 2)
    if mse == 0:
        psnr = 100
    else:
        psnr = 20 * np.log10(255.0 / np.sqrt(mse))
    
    # Calculate compression ratio
    compression_ratio = (total_coefficients / non_zero_coefficients) if non_zero_coefficients > 0 else 1
    
    return compressed.astype(np.uint8), psnr, compression_ratio


def image_to_base64(img_array):
    """
    Convert numpy array to base64 string for web display
    
    Args:
        img_array: Numpy array representing image
    Returns:
        Base64 encoded string
    """
    img = Image.fromarray(img_array)
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    img_base64 = base64.b64encode(buffer.read()).decode()
    return f"data:image/png;base64,{img_base64}"


# -----------------------------
# Flask Routes
# -----------------------------

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/compress', methods=['POST'])
def compress():
    """
    Handle image compression request
    
    Expects:
        - 'image' file in request
        - 'quality' integer 1-100 in request
    Returns:
        JSON with original image, compressed image, PSNR, and compression ratio
    """
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Get quality factor from request (default 50)
    quality_factor = int(request.form.get('quality', 50))
    quality_factor = max(1, min(100, quality_factor))  # Clamp between 1-100
    
    try:
        # Read image from upload
        file_bytes = np.frombuffer(file.read(), np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)
        
        if image is None:
            return jsonify({'error': 'Invalid image file'}), 400
        
        # Perform compression
        compressed_img, psnr, compression_ratio = compress_image(image, quality_factor)
        
        # Convert images to base64 for web display
        original_b64 = image_to_base64(image)
        compressed_b64 = image_to_base64(compressed_img)
        
        # Get the quantization matrix used
        Q = get_quantization_matrix(quality_factor)
        
        # Convert numpy types to Python native types for JSON serialization
        return jsonify({
            'original': original_b64,
            'compressed': compressed_b64,
            'psnr': float(psnr),
            'compression_ratio': float(compression_ratio),
            'quality': int(quality_factor),
            'dimensions': f"{int(image.shape[1])}x{int(image.shape[0])}",
            'quantization_matrix': Q.astype(int).tolist()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("DCT Image Compression Demo - Flask Web Interface")
    print("Visual Media Course Project")
    print("=" * 60)
    print("\nStarting server...")
    print("Open your browser and navigate to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
