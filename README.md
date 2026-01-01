# DCT Image Compression Demo - Flask Web Application

## Visual Media Course Project
**Title:** The Discrete Cosine Transform (DCT) in Image Compression: A Practical Study of Block-Based Transform Coding

---

## 📋 Overview

This is an interactive web application that demonstrates JPEG-style DCT image compression with adjustable quality settings. Perfect for educational presentations and understanding the fundamentals of lossy image compression.

---

## 🚀 Quick Start

### 1. Activate Virtual Environment
```bash
source visualenv/bin/activate
```

### 2. Run the Application
```bash
python app.py
```

### 3. Open Your Browser
Navigate to: **http://localhost:5000**

---

## 📚 Features

### Interactive Controls
- **Drag & Drop Upload**: Easy image selection
- **Quality Slider**: Adjust compression quality from 1-100
- **Preset Buttons**: Quick quality settings (Low/Medium/High)
- **Real-time Processing**: Instant visual feedback

### Metrics Display
- **PSNR (Peak Signal-to-Noise Ratio)**: Image quality measurement
- **Compression Ratio**: Coefficient reduction factor
- **Quality Factor**: Current compression setting
- **Image Dimensions**: Processed image size

### Visual Comparison
- Side-by-side original vs compressed images
- Clear visual demonstration of compression effects

---

## 🔬 Algorithm Steps

1. **Block Division**: Image divided into 8×8 pixel blocks
2. **DCT Transform**: Each block transformed to frequency domain
3. **Quantization**: DCT coefficients divided by quantization matrix (lossy step)
4. **Dequantization**: Multiply by quantization matrix
5. **IDCT**: Transform back to spatial domain
6. **Reconstruction**: Blocks reassembled into compressed image

---

## 📦 Dependencies

All dependencies are already installed in the virtual environment:

- **Flask** - Web framework
- **NumPy** - Numerical computations
- **OpenCV** - Image processing
- **SciPy** - DCT/IDCT functions
- **Matplotlib** - (for standalone script)
- **Pillow** - Image format handling

---

## 📁 Project Structure

```
visual media/
├── app.py                          # Flask application
├── dct_image_compression_demo.py   # Standalone matplotlib version
├── templates/
│   └── index.html                  # Web interface
├── static/
│   └── style.css                   # Styling
├── uploads/                        # Temporary uploaded files
└── visualenv/                      # Virtual environment
```

---

## 🎓 Educational Value

### For Presentations
- Clean, professional interface
- Clear visual demonstration of DCT compression
- Real-time parameter adjustment
- Quantitative metrics for analysis

### For Understanding JPEG
- Standard JPEG quantization matrix
- Quality scaling algorithm
- Block-based transform coding
- Frequency domain compression

### For Exams/Defense
- Well-commented code
- Clear algorithm steps
- Educational explanations
- Standard implementation

---

## 💡 Usage Tips

### Quality Settings
- **1-30**: High compression, visible artifacts, good for demonstration
- **30-70**: Balanced compression, typical JPEG range
- **70-100**: Low compression, high quality, minimal artifacts

### Best Images for Demo
- Images with clear details (faces, text, edges)
- Medium-sized images (500-2000 pixels)
- Grayscale or color (converted to grayscale)

### Understanding PSNR
- **> 40 dB**: Excellent quality, nearly identical to original
- **30-40 dB**: Good quality, compression artifacts barely visible
- **20-30 dB**: Moderate quality, some visible artifacts
- **< 20 dB**: Poor quality, significant degradation

---

## 🔧 Troubleshooting

### Port Already in Use
If port 5000 is busy, edit `app.py` line 226:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001 or other
```

### Image Not Loading
- Ensure image is valid format (JPG, PNG, BMP)
- Check file size < 16MB
- Try different browser if issues persist

### Virtual Environment Issues
```bash
# Recreate if needed
deactivate
python3 -m venv visualenv
source visualenv/bin/activate
pip install flask numpy opencv-python scipy pillow matplotlib
```

---

## 📊 Performance

- **Processing Time**: ~0.5-2 seconds for typical images
- **Memory Usage**: Minimal (processes in blocks)
- **Image Size Limit**: 16MB maximum upload

---

## 🎯 Learning Objectives Met

✅ Understand DCT in image compression  
✅ Implement JPEG-style quantization  
✅ Visualize compression trade-offs  
✅ Measure compression quality (PSNR)  
✅ Interactive parameter exploration  
✅ Professional presentation-ready tool  

---

## 📝 Notes for Presentation

### Key Points to Explain
1. **Why 8×8 blocks?** - JPEG standard, balance of efficiency and quality
2. **Quantization matrix** - Based on human visual perception
3. **Quality factor** - Controls quantization strength
4. **Lossy compression** - Cannot perfectly recover original
5. **PSNR metric** - Logarithmic quality measurement

### Demo Workflow
1. Show original image
2. Adjust quality slider from high to low
3. Point out increasing artifacts at low quality
4. Discuss PSNR values
5. Explain compression ratio meaning

---

## 🔄 Alternative Versions

### Standalone Script
Run `dct_image_compression_demo.py` for matplotlib-based version:
```bash
python dct_image_compression_demo.py
```
(Requires `sample.jpg` in the same directory)

### Web Application (This Version)
More interactive and presentation-friendly

---

## 👨‍🎓 Author Notes

This implementation prioritizes:
- **Clarity** over optimization
- **Educational value** over features
- **Standard algorithms** over custom solutions
- **Easy explanation** over complex techniques

Perfect for academic presentations where you need to explain each step clearly.

---

## 🆘 Support

For issues or questions during your presentation prep:
1. Check that virtual environment is activated
2. Verify all dependencies installed: `pip list`
3. Test with sample images first
4. Keep the standalone script as backup

---

**Good luck with your Visual Media course project! 🎓**
