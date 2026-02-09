# Contributing to OQR Encoder/Decoder

Thank you for your interest in contributing to the OQR Encoder/Decoder project! We welcome contributions from the community. This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Report issues in a professional manner
- Provide constructive feedback
- Help others learn and grow

## How to Contribute

### 1. Report Bugs

If you find a bug, please [open an issue](https://github.com/your-repo/issues) with:

- **Clear title** describing the bug
- **Detailed description** of the issue
- **Steps to reproduce** the bug
- **Expected behavior** vs actual behavior
- **Environment** (Python version, OS, etc.)
- **Error messages** or screenshots
- **Code snippet** if applicable

**Example:**
```
Title: Type 2 encoding fails with numeric values

Description:
When encoding Type 2 QR codes with numeric values (2, 3), the encoder crashes.

Steps to Reproduce:
1. Call encode('test', '2', data2=2, data3=3)
2. Observe error on line X of encoder.py

Expected: QR code should be generated
Actual: TypeError: object does not support item assignment

Environment:
- Python 3.9
- macOS 12.1
- OpenCV 4.5.5
```

### 2. Request Features

For feature requests, [open an issue](https://github.com/your-repo/issues) with:

- **Clear title** describing the feature
- **Detailed description** of what you want
- **Use case** explaining why it's needed
- **Possible implementation** (optional)
- **Examples** of how it would work

**Example:**
```
Title: Add batch processing API

Description:
Add an API endpoint to encode/decode multiple files in batch.

Use Case:
Processing thousands of product IDs for QR codes would be more efficient
with batch processing instead of one-by-one.

Example Usage:
result = batch_encode([
    {'name': 'product1', 'type': '2', 'data2': 'A', 'data3': 'B'},
    {'name': 'product2', 'type': '2', 'data2': 'C', 'data3': 'D'},
])
```

### 3. Submit Code Changes

#### Workflow

1. **Fork the repository**
   ```bash
   # On GitHub, click "Fork" button
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/your-username/OQR-encoder-decoder.git
   cd OQR-encoder-decoder
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/bug-description
   ```

4. **Install development dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/macOS
   # or
   venv\Scripts\activate  # Windows
   
   pip install -r requirements.txt
   pip install pytest pytest-cov black pylint
   ```

5. **Make your changes**
   - Follow the code style (see below)
   - Write or update tests
   - Update documentation

6. **Run tests**
   ```bash
   # Run all tests
   pytest
   
   # Run with coverage
   pytest --cov=.
   
   # Run specific test
   pytest tests/test_encoder.py::test_type2_encoding
   ```

7. **Format code**
   ```bash
   black encoder.py decoder.py app.py
   ```

8. **Check code quality**
   ```bash
   pylint encoder.py decoder.py app.py
   ```

9. **Commit changes**
   ```bash
   git add .
   git commit -m "Add: meaningful commit message"
   ```

10. **Push to your fork**
    ```bash
    git push origin feature/your-feature-name
    ```

11. **Open a Pull Request**
    - Go to GitHub and open a PR from your branch
    - Provide a clear description
    - Reference any related issues
    - Wait for review

#### Commit Message Format

Use clear, descriptive commit messages:

```
Add: New feature description
Fix: Bug description
Update: Modified feature description
Remove: Removed feature description
Refactor: Code reorganization description
Test: Test addition or modification
Docs: Documentation changes
```

Examples:
```bash
git commit -m "Add: support for AVIF image format"
git commit -m "Fix: TypeError when encoding with numeric values"
git commit -m "Update: improve error messages"
git commit -m "Refactor: simplify image conversion logic"
git commit -m "Test: add unit tests for image utilities"
git commit -m "Docs: update README with new examples"
```

### 4. Improve Documentation

Documentation improvements are always welcome!

- Fix typos
- Add examples
- Clarify instructions
- Add troubleshooting tips
- Translate documentation

Simply follow the code change workflow above.

---

## Code Style Guide

### Python Code Style

Follow [PEP 8](https://pep8.org/) with these guidelines:

#### Naming Conventions
```python
# Functions and variables: lowercase with underscores
def encode_qr_code():
    my_variable = "value"

# Classes: CamelCase
class OQRGenerator:
    pass

# Constants: UPPERCASE with underscores
MAX_FILE_SIZE = 20 * 1024 * 1024
```

#### Docstrings
```python
def encode(name, type, data3, data2, data1=None, format='png'):
    """
    Encodes data into an OQR code.
    
    Args:
        name (str): Name for the generated QR code
        type (str): QR type - "2" or "3"
        data3 (str): Third data field
        data2 (str): Second data field
        data1 (str, optional): First data field. Defaults to None.
        format (str, optional): Output format. Defaults to 'png'.
    
    Returns:
        str: Path to generated QR code or None if failed
    
    Raises:
        ValueError: If type is not "2" or "3"
    
    Example:
        >>> result = encode('test', '2', 'A', 'B')
        >>> print(result)
        'static/generated/test.png'
    """
```

#### Comments
```python
# Use comments to explain WHY, not WHAT
# Bad: Add 1 to i
i += 1

# Good: Increment counter for next iteration
i += 1

# For complex logic, add explanatory comments
# Convert BGRA to BGR because JPEG doesn't support alpha channel
if format in ('jpg', 'jpeg'):
    image = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)
```

#### Line Length
- Maximum 100 characters per line
- Break long lines appropriately

```python
# Bad - too long
result = encode('my_qr', '2', data2='HelloWorldThisIsMuchLongerData', data3='MoreData')

# Good
result = encode(
    'my_qr',
    '2',
    data2='HelloWorldThisIsMuchLongerData',
    data3='MoreData'
)
```

### File Organization

```python
"""Module docstring at top of file."""

# Standard library imports
import os
import sys

# Third-party imports
import cv2
import numpy as np

# Local imports
from image_utils import validate_format

# Module-level constants
DEFAULT_FORMAT = 'png'

# Classes (alphabetically by name)
class Class1:
    pass

class Class2:
    pass

# Functions (public functions first, then private)
def public_function():
    pass

def _private_function():
    pass

if __name__ == "__main__":
    pass
```

### Error Handling

```python
# Good - specific exception handling
try:
    image = cv2.imread(file_path)
except FileNotFoundError:
    print(f"Error: File not found: {file_path}")
except Exception as e:
    print(f"Error reading file: {e}")

# Bad - too broad
try:
    image = cv2.imread(file_path)
except:
    pass
```

---

## Testing Guidelines

### Writing Tests

```python
import pytest
from encoder import encode

def test_type2_encoding():
    """Test Type 2 encoding with basic data."""
    result = encode('test', '2', data2='A', data3='B')
    assert result is not None
    assert result.endswith('.png')

def test_invalid_type():
    """Test that invalid type raises appropriate error."""
    with pytest.raises(ValueError):
        encode('test', '4', data2='A', data3='B')

def test_format_validation():
    """Test format validation and fallback."""
    result = encode('test', '2', data2='A', data3='B', format='invalid')
    # Should fallback to PNG
    assert result.endswith('.png')
```

### Test Organization

```
tests/
├── __init__.py
├── test_encoder.py
├── test_decoder.py
├── test_image_utils.py
└── test_formats.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_encoder.py

# Run specific test
pytest tests/test_encoder.py::test_type2_encoding

# Run with coverage
pytest --cov=. --cov-report=html

# Run with verbose output
pytest -vv
```

### Coverage Requirements

- Aim for >80% code coverage
- All new functions should have tests
- Test both happy path and error cases

---

## Pull Request Process

### What to Include

Your PR should include:

1. **Clear title** describing the change
2. **Detailed description** of what changed and why
3. **Reference to related issue(s)** if applicable
4. **Screenshots** if UI changes
5. **Test results** showing tests pass
6. **Updated documentation** if needed

### PR Template

```markdown
## Description
Briefly describe your changes and why they were made.

Fixes #(issue number)
Related to #(issue number)

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the tests you ran and how to reproduce them:
- [ ] Test A
- [ ] Test B
- [ ] Test C

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] All tests pass
- [ ] No new warnings
```

### Review Process

1. Code review (style, logic, tests)
2. Automated tests must pass
3. Approval from maintainers
4. Merge and close issue

---

## Development Setup

### Initial Setup

```bash
# Clone and setup
git clone https://github.com/your-username/OQR-encoder-decoder.git
cd OQR-encoder-decoder

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest pytest-cov black pylint

# Setup git hooks (optional)
pip install pre-commit
pre-commit install
```

### Useful Commands

```bash
# Run development server
python3 app.py

# Run tests with coverage
pytest --cov=. --cov-report=html

# Format code
black .

# Check code quality
pylint *.py

# Build documentation
cd docs
make html
```

---

## Release Process

Only maintainers release new versions:

1. Update version in `__init__.py`
2. Update `CHANGELOG.md`
3. Tag the release: `git tag v1.0.0`
4. Push tag: `git push origin v1.0.0`
5. Create release on GitHub
6. Publish to PyPI (if applicable)

---

## Resources

- [Python Enhancement Proposals (PEP)](https://www.python.org/dev/peps/)
- [PEP 8 Style Guide](https://pep8.org/)
- [PEP 257 Docstring Conventions](https://www.python.org/dev/peps/pep-0257/)
- [Git Branching Model](https://git-scm.com/book/en/v2)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

## Questions?

- Check existing [issues](https://github.com/your-repo/issues)
- Review [documentation](README.md)
- Email the maintainers

---

## Thank You! 🎉

Your contributions help improve the project for everyone. We appreciate your time and effort!

---

*Last Updated: February 9, 2026*
