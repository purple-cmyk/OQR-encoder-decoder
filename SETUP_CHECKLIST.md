# Development Checklist & Setup Guide

This document serves as a checklist for setting up the OQR Encoder/Decoder project and ensuring all components are working correctly.

## ✅ Pre-Installation Checklist

- [ ] Python 3.8 or higher installed
- [ ] pip package manager available
- [ ] Virtual environment capability (venv or virtualenv)
- [ ] Git installed (for version control)
- [ ]200+ MB free disk space
- [ ] Administrator/sudo access for system packages (if needed)

## ✅ Installation Checklist

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd OQR-encoder-decoder
```
- [ ] Repository cloned successfully
- [ ] All files present

### Step 2: Setup Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```
- [ ] Virtual environment created
- [ ] Virtual environment activated (prompt shows `(venv)`)

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```
- [ ] pip upgraded
- [ ] All packages installed
- [ ] No dependency conflicts

### Step 4: Verify Installation
```bash
python3 -c "from encoder import encode; print('✅ Installation successful!')"
```
- [ ] Import successful
- [ ] No error messages

## ✅ Directory Structure Verification

Verify that all required directories exist:

```bash
# Create missing directories
mkdir -p static/generated
mkdir -p uploads
mkdir -p Processing/qrcode/image/styles/moduledrawers
```

Check directory structure:
```bash
ls -la
```

- [ ] `static/` directory exists
- [ ] `static/generated/` directory exists and is writable
- [ ] `uploads/` directory exists and is writable
- [ ] `templates/` directory exists
- [ ] `Processing/` directory exists

## ✅ Configuration Checklist

### config.py
- [ ] Review `config.py` settings
- [ ] Verify `UPLOAD_FOLDER` is correct
- [ ] Verify `MAX_CONTENT_LENGTH` is appropriate
- [ ] Check `ALLOWED_EXTENSIONS` includes needed formats

### Secret Key (Production)
For production deployment:
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```
- [ ] SECRET_KEY changed from default
- [ ] New secret key is secure and stored safely

## ✅ Dependency Verification

Run verification script:
```bash
python3 << EOF
import sys
try:
    import cv2
    import numpy as np
    import flask
    import zxingcpp
    print("✅ All dependencies imported successfully!")
    print(f"   Python: {sys.version.split()[0]}")
    print(f"   OpenCV: {cv2.__version__}")
    print(f"   NumPy: {np.__version__}")
    print(f"   Flask: {flask.__version__}")
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    sys.exit(1)
EOF
```

- [ ] All imports successful
- [ ] Versions compatible

## ✅ Database Check

If using SQLite (for future features):
```bash
# Check for database files
ls -la *.db 2>/dev/null || echo "No databases found (OK for initial setup)"
```

- [ ] Database exists or will be created on first use

## ✅ File Permissions

Check and fix permissions:
```bash
# Make scripts executable
chmod +x app.py encoder.py decoder.py

# Ensure write access to generated/uploaded
chmod 755 static
chmod 755 static/generated
chmod 755 uploads
```

- [ ] Scripts are executable
- [ ] Generated directory is writable
- [ ] Uploads directory is writable

## ✅ First Run Checklist

### Option A: Web Interface
```bash
python3 app.py
```

- [ ] Server starts without errors
- [ ] No port conflicts
- [ ] Can access http://localhost:5000
- [ ] Encoder page loads
- [ ] Decoder page loads

### Option B: Test Encoding
```bash
python3 -c "
from encoder import encode
result = encode('test_installation', '2', data2='Test', data3='Data')
print(f'Generated: {result}')
"
```

- [ ] No errors
- [ ] File created in `static/generated/`
- [ ] File is valid PNG

### Option C: Test Decoding
```bash
python3 -c "
from decoder import decode
v1, v2, v3 = decode('static/generated/test_installation.png')
print(f'Decoded: {v1}, {v2}, {v3}')
"
```

- [ ] Decoding successful
- [ ] Values match encoded data

## ✅ Documentation Checklist

Verify all documentation files exist:
- [ ] `README.md` - Main documentation
- [ ] `IMAGE_FORMAT_SUPPORT.md` - Format details
- [ ] `FORMAT_QUICK_REFERENCE.md` - Quick start
- [ ] `CONTRIBUTING.md` - Contribution guidelines
- [ ] `IMPLEMENTATION_SUMMARY.md` - Technical details
- [ ] `LICENSE` - License file

## ✅ Code Quality Checklist

### Style Check (Optional)
```bash
pip install black pylint
black *.py
pylint encoder.py decoder.py --disable=C0111,C0103
```

- [ ] Code formatted with black
- [ ] Pylint warnings reviewed
- [ ] No critical issues

### Testing (Optional)
```bash
python3 test_formats.py
```

- [ ] All format tests pass
- [ ] No errors reported

## ✅ Git Setup Checklist

```bash
# Check git status
git status

# Configure git (if not already done)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Check remote
git remote -v
```

- [ ] Git repository initialized
- [ ] Remote configured correctly
- [ ] Ready for commits

## ✅ Environment Variables (Optional)

For development/debugging:
```bash
export FLASK_ENV=development
export OQR_DEBUG=1
```

- [ ] Environment variables set (if needed)
- [ ] Flask running in development mode

## ✅ Security Checklist

### Development Setup
- [ ] Running on localhost only
- [ ] Debug mode only for development
- [ ] No sensitive data in code
- [ ] `.gitignore` configured properly

### Production Setup
- [ ] SECRET_KEY is unique and secure
- [ ] HTTPS enabled
- [ ] Debug mode disabled
- [ ] Running on production server (Gunicorn, etc.)
- [ ] Environment variables for secrets
- [ ] File upload validation enabled

## ✅ Production Deployment Checklist

If deploying to production:

```bash
# Install production server
pip install gunicorn

# Run with production server
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or with proper configuration
gunicorn -w 4 -b 127.0.0.1:5000 -u appuser app:app
```

- [ ] Production WSGI server installed
- [ ] Server configuration complete
- [ ] Reverse proxy configured (nginx/Apache)
- [ ] SSL/TLS certificates installed
- [ ] Monitoring/logging configured
- [ ] Backup strategy in place

## ✅ Testing & Validation

Run comprehensive tests:

```bash
# Unit tests
python3 -m pytest tests/ -v

# Format tests
python3 test_formats.py

# Manual testing
python3 << EOF
from encoder import encode
from decoder import decode

print("Testing Type 2...")
result = encode('manual_test_2', '2', data2='Type2A', data3='Type2B', format='png')
print(f"  PNG: {result}")

result = encode('manual_test_2', '2', data2='Type2A', data3='Type2B', format='jpg')
print(f"  JPG: {result}")

print("Testing Type 3...")
result = encode('manual_test_3', '3', data1='Type3A', data2='Type3B', data3='Type3C')
print(f"  Generated: {result}")

print("Testing Decoding...")
v1, v2, v3 = decode(result)
print(f"  Decoded: {v1}, {v2}, {v3}")

print("✅ All tests passed!")
EOF
```

- [ ] All tests pass
- [ ] No error messages
- [ ] Outputs are as expected

## ✅ Backup & Version Control

```bash
# Create backup
tar -czf oqr-backup-$(date +%Y%m%d).tar.gz OQR-encoder-decoder/

# Commit initial setup
git add .
git commit -m "Initial project setup with all documentation"
git push origin main
```

- [ ] Backup created
- [ ] Initial commit made
- [ ] Changes pushed to repository

## ✅ Troubleshooting

If you encounter issues:

1. **Check Python version:**
   ```bash
   python3 --version  # Should be 3.8 or higher
   ```

2. **Verify virtual environment is activated:**
   ```bash
   which python  # Should show path to venv
   ```

3. **Check all dependencies:**
   ```bash
   pip list | grep -E "opencv|numpy|flask|zxing"
   ```

4. **Review error logs:**
   ```bash
   # Check Flask logs
   tail -f /var/log/oqr-app.log
   ```

5. **Test network connectivity:**
   ```bash
   curl http://localhost:5000
   ```

See [README.md](README.md#-troubleshooting) for detailed troubleshooting.

## ✅ Next Steps

1. **Explore the codebase:**
   - Review `encoder.py` for encoding logic
   - Review `decoder.py` for decoding logic
   - Check `image_utils.py` for format handling

2. **Try example use cases:**
   - Generate QR codes for products
   - Decode existing QR codes
   - Test different image formats

3. **Customize for your needs:**
   - Modify error correction levels if needed
   - Add custom image processing
   - Integrate with your application

4. **Deploy to production:**
   - Follow production deployment checklist
   - Setup monitoring and logging
   - Plan for scaling

## 📞 Support

If you need help:
- Check [README.md](README.md)
- Review [CONTRIBUTING.md](CONTRIBUTING.md)
- See [IMAGE_FORMAT_SUPPORT.md](IMAGE_FORMAT_SUPPORT.md)

---

## Setup Completion Summary

**Installation Date:** ________________

**Python Version:** ________________

**Virtual Environment:** ________________ (venv, conda, other)

**Status:** 
- [ ] All checks passed ✅
- [ ] Some issues found (see notes below)

**Notes:**
```
_________________________________________________________________

_________________________________________________________________

_________________________________________________________________
```

**Verified by:** ________________

**Date:** ________________

---

You're all set! Happy coding! 🚀

*Last Updated: February 9, 2026*
