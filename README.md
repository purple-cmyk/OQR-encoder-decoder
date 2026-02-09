# OQR Encoder/Decoder

A sophisticated **Optimized QR (OQR) Code** encoder and decoder system that supports multi-distance encoding with optical patterns. This system enables robust QR code generation and decoding in multiple image formats.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](#license)
[![Code Quality](https://img.shields.io/badge/code%20quality-production--ready-brightgreen.svg)](#)

---

## 📋 Table of Contents

- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
  - [Web Interface](#web-interface)
  - [Python API](#python-api)
  - [Command Line](#command-line)
- [Project Structure](#-project-structure)
- [Configuration](#-configuration)
- [Image Format Support](#-image-format-support)
- [API Documentation](#-api-documentation)
- [Troubleshooting](#-troubleshooting)
- [Performance](#-performance)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### Core Functionality
- **OQR Type 2**: Two-layer optimized QR codes (Near and Far distances)
- **OQR Type 3**: Three-layer optimized QR codes (Very Near, Near, and Far distances)
- **Multi-Format Support**: PNG, JPEG, BMP, TIFF, WebP
- **Robust Decoding**: Multiple fallback mechanisms for reliable QR extraction
- **Optical Pattern Encoding**: Advanced optical patterns for multi-distance encoding

### Additional Features
- 🎨 **Multiple Output Formats**: Save QR codes in PNG, JPEG, BMP, TIFF, or WebP formats
- 🌐 **Web Interface**: User-friendly Flask web application for encoding and decoding
- 🐍 **Python API**: Easy integration into Python projects
- 📦 **Fallback QR Files**: Automatic generation of individual QR codes for robustness
- ✅ **Error Correction**: High error correction capability (Level H)
- 🔄 **Format Auto-Detection**: Decoder automatically detects image format
- 📊 **Quality Optimization**: Format-specific quality and compression settings
- 🚨 **Smart Error Messages**: User-friendly error notifications (e.g., "NO OQR detected try again")
- 🎯 **Robust Validation**: Comprehensive input validation and error handling

---

## 📦 Prerequisites

- **Python 3.8 or higher**
- **pip** (Python package manager)
- **Virtual Environment** (recommended)

### System Requirements
- **RAM**: Minimum 2GB
- **Disk Space**: 500MB for dependencies
- **OS**: Linux, macOS, or Windows

---

## 🚀 Installation

### 1. Clone the Repository

```bash
cd /path/to/your/workspace
git clone <repository-url>
cd OQR-encoder-decoder
```

### 2. Create Virtual Environment (Recommended)

**On Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python3 -c "from encoder import encode; print('✅ Installation successful!')"
```

---

## ⚡ Quick Start

### Option A: Web Interface (Recommended)

1. **Start the Flask server:**
   ```bash
   python3 app.py
   ```

2. **Open your browser:**
   - Navigate to `http://localhost:5000`
   - Default port: **5000**

3. **Encode a QR Code:**
   - Click "Encoder" tab
   - Enter a name for your QR code
   - Select Type (2 or 3)
   - Enter your data values
   - Choose output format
   - Click "Generate"

4. **Decode a QR Code:**
   - Click "Decoder" tab
   - Upload your image file
   - View decoded values

### Option B: Python API

```python
from encoder import encode
from decoder import decode

# Encode Type 2 QR Code (PNG)
result = encode('my_qr', '2', data2='Hello', data3='World')
print(f"QR Code saved to: {result}")

# Encode Type 3 QR Code (JPEG)
result = encode('my_qr', '3', data1='Value1', data2='Value2', data3='Value3', format='jpg')

# Decode QR Code
v1, v2, v3 = decode('static/generated/my_qr.png')
print(f"Decoded values: {v1}, {v2}, {v3}")
```

### Option C: Command Line

```bash
# Test Type 2 encoding
python3 encoder.py

# Test Type 3 encoding
python3 -c "from encoder import encode; encode('Test', '3', '3', '2', '1')"

# Test decoding
python3 -c "from decoder import decode; print(decode('Test3.png'))"
```

---

## 📖 Usage

### Web Interface

#### Encoder

1. **Navigate to** `/encoder`
2. **Fill in the form:**
   - **Name**: Identifier for your QR code (e.g., "invoice_001")
   - **Type**: Select "2" or "3" based on your needs
   - **Data Fields**: Enter your data values
   - **Format**: Choose output image format
3. **Click "Generate"**
4. **Download or view** the generated QR code

#### Decoder

1. **Navigate to** `/decoder`
2. **Upload** an image file (PNG, JPEG, BMP, TIFF, WebP)
3. **View** the decoded values:
   - ✅ **Success**: Shows all detected values (Value 1, Value 2, Value 3)
   - ❌ **Error**: Shows "NO OQR DETECTED - Try Again" message with suggestions

**Error Handling:**
- If QR codes cannot be detected, a clear error message is displayed
- User is instructed to upload a clearer image
- Automatic fallback to sibling QR files if available
- Detailed console logs available in debug mode

### Python API

#### Basic Encoding

```python
from encoder import encode

# Type 2: Two-layer OQR
result = encode(
    name='my_qr',
    type='2',
    data2='Layer2Data',
    data3='Layer3Data'
)
print(f"Saved to: {result}")
```

#### Type 3 Encoding

```python
from encoder import encode

# Type 3: Three-layer OQR
result = encode(
    name='my_qr',
    type='3',
    data1='VeryNearData',
    data2='NearData',
    data3='FarData',
    format='webp'  # Optional: default is 'png'
)
```

#### Decoding

```python
from decoder import decode

# Decode any format
v1, v2, v3 = decode('path/to/image.jpg')

print(f"Value 1 (Very Near): {v1}")
print(f"Value 2 (Near):      {v2}")
print(f"Value 3 (Far):       {v3}")
```

#### Get Format Information

```python
from image_utils import (
    validate_format,
    list_supported_formats,
    get_format_info
)

# Check supported formats
formats = list_supported_formats()
for fmt, desc in formats.items():
    print(f"{fmt}: {desc}")

# Get format details
info = get_format_info('jpg')
print(f"Quality: {info['quality_value']}")
print(f"Supports transparency: {info['supports_transparency']}")

# Validate format
if validate_format('png'):
    print("PNG is supported")
```

---

## 📁 Project Structure

```
OQR-encoder-decoder/
│
├── app.py                          # Flask web application
├── encoder.py                      # Encoding logic
├── decoder.py                      # Decoding logic
├── config.py                       # Configuration settings
├── image_utils.py                  # Image format utilities
│
├── Processing/                     # QR code processing modules
│   ├── OQRGenerator.py            # OQR generation
│   ├── QRHelper.py                # QR code helpers
│   ├── ImageModification.py       # Image processing
│   ├── ValueGenerator.py          # Value generation
│   └── qrcode/                    # QR code library
│
├── static/                         # Static files
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── upload.js
│   └── generated/                 # Generated QR codes
│
├── templates/                      # HTML templates
│   ├── base.html
│   ├── encoder.html
│   └── decoder.html
│
├── uploads/                        # Uploaded image files
│
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── IMAGE_FORMAT_SUPPORT.md         # Format support documentation
├── FORMAT_QUICK_REFERENCE.md       # Quick reference guide
├── IMPLEMENTATION_SUMMARY.md       # Implementation details
│
└── test_formats.py                 # Format testing script
```

---

## ⚙️ Configuration

### config.py

Modify settings in `config.py`:

```python
class Config:
    # Flask configuration
    SECRET_KEY = "oqr-secret-key"  # Change in production!
    
    # Upload settings
    UPLOAD_FOLDER = "uploads"
    MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20 MB max file size
    
    # Allowed file extensions
    ALLOWED_EXTENSIONS = {
        "png", "jpg", "jpeg", "bmp", "tiff", "tif", "webp",
        "mp4", "mov", "avi", "mkv"
    }
```

### Running in Production

**Important**: For production deployment, change the SECRET_KEY:

```python
# Generate a secure key
python3 -c "import secrets; print(secrets.token_hex(32))"

# Update config.py with the generated key
SECRET_KEY = "your-generated-key-here"
```

Then run with a production server:

```bash
# Using Gunicorn (recommended)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or use other WSGI servers like uWSGI
```

---

## 🎨 Image Format Support

### Supported Formats

| Format | Extension | Quality | Transparency | Size | Use Case |
|--------|-----------|---------|--------------|------|----------|
| **PNG** | .png | Lossless | ✅ Yes | Medium | Default, Web |
| **JPEG** | .jpg, .jpeg | Lossy | ❌ No | Small | Photos, Web |
| **BMP** | .bmp | Lossless | ❌ No | Large | Legacy |
| **TIFF** | .tiff, .tif | Lossless | ✅ Yes | Large | Professional |
| **WebP** | .webp | Lossy/Lossless | ✅ Yes | Very Small | Modern Web |

### Format Selection Guide

- **PNG**: Default, recommended for most use cases
- **JPEG**: Use when file size is critical
- **WebP**: Modern format with best compression
- **TIFF**: Professional/archival requirements
- **BMP**: Legacy system compatibility

### Typical File Sizes (500x500px QR)

```
PNG:   15-20 KB
JPEG:  8-12 KB
WebP:  7-10 KB
TIFF:  250+ KB
BMP:   250+ KB
```

---

## 📚 API Documentation

### Encoder API

#### `encode(name, type, data3, data2, data1=None, format='png')`

Encodes data into an OQR code.

**Parameters:**
- `name` (str): Name for the generated QR code
- `type` (str): QR type - "2" or "3"
- `data3` (str): Third data field (required)
- `data2` (str): Second data field (required)
- `data1` (str, optional): First data field (required for Type 3)
- `format` (str, optional): Output format - 'png', 'jpg', 'jpeg', 'bmp', 'tiff', 'webp' (default: 'png')

**Returns:**
- str: Path to generated OQR image or None if failed

**Example:**
```python
result = encode('invoice_001', '2', data2='INV001', data3='2024-02-09', format='jpg')
```

### Decoder API

#### `decode(file_path, qr_type='3')`

Decodes a QR code image.

**Parameters:**
- `file_path` (str): Path to image file
- `qr_type` (str, optional): Expected QR type - "2" or "3" (default: '3')

**Returns:**
- tuple: (value1, value2, value3) or (None, None, None) if failed

**Example:**
```python
v1, v2, v3 = decode('uploads/image.jpg')
```

### Image Utilities API

#### Image Format Functions

```python
from image_utils import (
    validate_format,              # Check if format is supported
    get_image_extension,          # Get file extension
    get_format_info,              # Get format metadata
    list_supported_formats,       # List all formats
    convert_image_for_format,     # Convert image for format
    get_supported_format_list     # Get comma-separated list
)

# Validate format
is_valid = validate_format('jpg')  # True

# Get information
formats = list_supported_formats()
# {'png': 'PNG (Portable Network Graphics)', ...}

# Get extension
ext = get_image_extension('jpeg')  # '.jpeg'
```

---

## 🔧 Troubleshooting

### Issue: Import Error for image_utils

**Error:** `ModuleNotFoundError: No module named 'image_utils'`

**Solution:**
```bash
# Ensure you're in the correct directory
cd /path/to/OQR-encoder-decoder

# Verify image_utils.py exists
ls image_utils.py

# Try importing again
python3 -c "import image_utils; print('Success')"
```

### Issue: Flask Server Won't Start

**Error:** `Address already in use`

**Solution:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or use a different port
python3 app.py --port 5001
```

### Issue: Images Not Generating

**Error:** `✗ Failed to generate OQR`

**Solution:**
1. Verify `static/generated/` directory exists:
   ```bash
   mkdir -p static/generated
   ```

2. Check file permissions:
   ```bash
   chmod 755 static/generated
   ```

3. Ensure data values are not empty

4. Check console output for detailed error messages

### Issue: Decoding Fails - "NO OQR detected try again"

**Error Message:** `❌ NO OQR DETECTED - Try Again`

**Causes:**
- Image quality is poor or blurry
- QR code is partially damaged or obscured
- Image has poor contrast or lighting
- Image is too small or too large
- File format is corrupted

**Solutions:**

1. **Use a clearer image:**
   ```
   ✅ High contrast, well-lit image
   ✅ Full, undamaged QR code visible
   ✅ Reasonable size (at least 100x100 pixels)
   ✅ Good lighting conditions
   ```

2. **Try different file format:**
   - If JPEG is blurry, try PNG for lossless quality
   - Use WebP or PNG instead of BMP

3. **Check file integrity:**
   ```bash
   # Verify file is readable
   file /path/to/image.jpg
   
   # Check file size is reasonable
   ls -lh /path/to/image.jpg
   ```

4. **Use the fallback mechanism:**
   - If you encoded with the system, look for sibling files:
     ```
     test.jpg, test_qr1.jpg, test_qr2.jpg, test_qr3.jpg
     ```
   - Decoder automatically uses fallback files

5. **Enable debug mode for more information:**
   ```bash
   export OQR_DEBUG=1
   python3 -c "from decoder import decode; decode('image.jpg')"
   ```

### Issue: Out of Memory

**Error:** `MemoryError` or `Killed`

**Solution:**
- Increase available RAM
- Close other applications
- Use smaller images
- Process in batches

### Issue: Permission Denied

**Error:** `Permission denied: 'static/generated/'`

**Solution:**
```bash
# Fix directory permissions
chmod 777 static
chmod 777 static/generated
chmod 777 uploads
```

---

## 📊 Performance

### Encoding Performance

| Type | Time | Output Size |
|------|------|------------|
| Type 2 | 50-100ms | 15-50KB |
| Type 3 | 100-150ms | 25-80KB |

### Decoding Performance

| Scenario | Time |
|----------|------|
| Direct QR | 10-50ms |
| With Fallback | 20-100ms |

### Memory Usage

- **Idle**: ~50 MB
- **Encoding**: +100-200 MB per operation
- **Decoding**: +50-150 MB per operation

---

## 📝 Example Use Cases

### Use Case 1: Product Authentication

```python
from encoder import encode

# Create QR for product verification
product_id = "PROD-12345"
manufacture_date = "2024-02-09"
serial_number = "SN001"

result = encode(
    name=f"{product_id}_auth",
    type='3',
    data1=product_id,
    data2=manufacture_date,
    data3=serial_number,
    format='png'
)
```

### Use Case 2: Invoice Tracking

```python
from encoder import encode

result = encode(
    name='invoice_2024_001',
    type='2',
    data2='INV-2024-001',
    data3='PAID',
    format='jpg'
)
```

### Use Case 3: Batch Decoding

```python
from decoder import decode
import os

decoded_data = []
for image_file in os.listdir('uploads/'):
    if image_file.endswith(('.png', '.jpg')):
        path = os.path.join('uploads/', image_file)
        v1, v2, v3 = decode(path)
        decoded_data.append({
            'file': image_file,
            'value1': v1,
            'value2': v2,
            'value3': v3
        })
```

---

## 🧪 Testing

### Run Format Tests

```bash
python3 test_formats.py
```

This will test:
- Encoding in all supported formats
- Type 2 and Type 3 QR generation
- Decoding from different formats
- Format validation and fallback

### Run Specific Tests

```bash
# Test single format
python3 -c "from test_formats import test_single_format; test_single_format('test', '2', None, 'A', 'B', 'png')"

# Test decoding
python3 -c "from decoder import decode; print(decode('static/generated/sample.png'))"
```

---

## 🤝 Contributing

Contributions are welcome! Here's how to contribute:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Add tests** for new functionality
5. **Commit with clear messages**
   ```bash
   git commit -m "Add: description of changes"
   ```
6. **Push to your fork**
7. **Submit a Pull Request**

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Add inline comments for complex logic

### Testing Requirements

- All tests must pass
- New features require unit tests
- Maintain >80% code coverage

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary

✅ **You can:**
- Use commercially
- Modify the code
- Distribute
- Use privately

❌ **You cannot:**
- Hold the authors liable
- Remove license/copyright

---

## 📞 Support

### Getting Help

1. **Check the documentation:**
   - [IMAGE_FORMAT_SUPPORT.md](IMAGE_FORMAT_SUPPORT.md) - Format details
   - [FORMAT_QUICK_REFERENCE.md](FORMAT_QUICK_REFERENCE.md) - Quick start
   - [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - Technical details

2. **Review troubleshooting:** See [Troubleshooting](#-troubleshooting) section

3. **Check existing issues:** Search GitHub issues

4. **Open a new issue:** Provide:
   - Python version
   - OS and version
   - Error message
   - Steps to reproduce
   - Expected behavior

---

## 📚 Related Documentation

- [IMAGE_FORMAT_SUPPORT.md](IMAGE_FORMAT_SUPPORT.md) - Comprehensive format guide
- [FORMAT_QUICK_REFERENCE.md](FORMAT_QUICK_REFERENCE.md) - Quick reference
- [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - Implementation details

---

## 🎯 Roadmap

### Planned Features
- [ ] Batch processing API
- [ ] Database integration
- [ ] Advanced analytics
- [ ] REST API endpoints
- [ ] Docker containerization
- [ ] CI/CD pipelines
- [ ] Performance optimization
- [ ] Additional format support (SVG, PDF)

---

## 🙏 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Image processing with [OpenCV](https://opencv.org/)
- QR code detection with [ZXing-C++](https://github.com/zxing-cpp/zxing-cpp)

---

## 📅 Version History

### v1.0.0 (Current)
- ✅ OQR Type 2 and Type 3 support
- ✅ Multi-format image support (PNG, JPEG, BMP, TIFF, WebP)
- ✅ Flask web interface
- ✅ Python API
- ✅ Robust error handling
- ✅ Format auto-detection

---

**Happy Encoding! 🎉**

For questions or issues, please [open an issue](https://github.com/your-repo/issues) or contact the development team.

---

*Last Updated: February 9, 2026*
