# Contributing to File Converter CLI

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [How to Contribute](#how-to-contribute)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Adding New Features](#adding-new-features)

## Code of Conduct

This project follows a simple code of conduct:

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect differing viewpoints and experiences

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally
3. **Create a branch** for your changes
4. **Make your changes** with clear commit messages
5. **Push to your fork** and submit a pull request

## Development Setup

### Prerequisites

- Python 3.8+
- Git
- Virtual environment tool

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/file-converter-cli.git
cd file-converter-cli

# Add upstream remote
git remote add upstream https://github.com/ORIGINAL_OWNER/file-converter-cli.git

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# source venv/bin/activate     # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black mypy flake8
```

### Running the Application

```bash
# Run in development mode
python -m src.main

# Run with specific command
python -m src.main convert test.jpg --to png
```

## Project Structure

```
file-converter-cli/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── cli.py               # CLI commands
│   ├── converters/          # Converter implementations
│   │   ├── base.py          # Base classes
│   │   ├── image_converter.py
│   │   ├── pdf_converter.py
│   │   └── document_converter.py
│   ├── utils/               # Utility modules
│   │   ├── file_handler.py
│   │   ├── validation.py
│   │   └── batch_processor.py
│   └── ui/                  # User interface
│       ├── formatting.py
│       ├── progress.py
│       └── menus.py
├── tests/                   # Test files
├── docs/                    # Documentation
├── examples/                # Example files
├── requirements.txt         # Dependencies
└── README.md
```

### Key Modules

- **converters/**: File conversion logic
- **utils/**: Helper functions and utilities
- **ui/**: Terminal user interface components
- **cli.py**: Command-line interface definitions
- **main.py**: Application entry point

## How to Contribute

### Reporting Bugs

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - System information (OS, Python version)
   - Error messages or screenshots

### Suggesting Enhancements

1. **Check existing issues** and discussions
2. **Create an issue** describing:
   - The enhancement and why it's useful
   - Possible implementation approach
   - Any alternatives considered

### Submitting Changes

1. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following coding standards

3. **Test your changes** thoroughly

4. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: brief description"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request** on GitHub

## Coding Standards

### Python Style

Follow PEP 8 with these specifics:

- **Line length**: 100 characters max
- **Indentation**: 4 spaces (no tabs)
- **Imports**: Group stdlib, third-party, local
- **Naming**:
  - Classes: `PascalCase`
  - Functions/variables: `snake_case`
  - Constants: `UPPER_SNAKE_CASE`

### Code Formatting

Use Black for automatic formatting:

```bash
black src/
```

### Type Hints

Use type hints for function parameters and returns:

```python
def convert_file(input_path: Path, output_path: Path) -> Path:
    """Convert a file."""
    # Implementation
    return output_path
```

### Documentation

- **Docstrings**: Use for all public classes and functions
- **Comments**: Explain "why", not "what"
- **README**: Update for new features

**Docstring Format:**

```python
def example_function(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Longer description if needed, explaining what the function does
    and any important details.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: Description of when this is raised
    """
    pass
```

### Error Handling

- Use specific exception types
- Provide helpful error messages
- Clean up resources properly

```python
try:
    result = risky_operation()
except SpecificError as e:
    raise ConversionError(f"Failed to convert: {str(e)}")
finally:
    cleanup_resources()
```

## Testing

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_image_converter.py

# Run with coverage
pytest --cov=src tests/
```

### Writing Tests

Create test files in `tests/` directory:

```python
import pytest
from pathlib import Path
from src.converters.image_converter import ImageConverter

def test_image_conversion():
    """Test basic image conversion."""
    converter = ImageConverter()
    result = converter.convert(
        Path("test.png"),
        Path("output.jpg")
    )
    assert result.exists()
```

### Test Guidelines

- Test happy path and edge cases
- Use descriptive test names
- Mock external dependencies
- Clean up test files after tests

## Pull Request Process

### Before Submitting

1. **Update documentation** if needed
2. **Add tests** for new features
3. **Run tests** and ensure they pass
4. **Format code** with Black
5. **Check types** with mypy (if applicable)
6. **Update CHANGELOG** (if exists)

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added (if applicable)
- [ ] Manual testing performed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings generated
```

### Review Process

1. Maintainer reviews code
2. Feedback provided (if needed)
3. Make requested changes
4. Approval and merge

## Adding New Features

### Adding a New Converter

1. **Create converter file** in `src/converters/`:

```python
from src.converters.base import BaseConverter, FileFormat

class NewConverter(BaseConverter):
    def __init__(self):
        super().__init__()
        # Register supported conversions
        self.supported_conversions[(FileFormat.X, FileFormat.Y)] = "X to Y"
    
    def convert(self, input_path: Path, output_path: Path, **options) -> Path:
        # Implementation
        pass
    
    def validate_input(self, input_path: Path) -> bool:
        # Validation logic
        pass
    
    def get_supported_formats(self) -> Dict[str, list]:
        return {'input': ['x'], 'output': ['y']}
```

2. **Register in factory** (`base.py`):

```python
# In ConverterFactory.get_converter()
from src.converters.new_converter import NewConverter
cls.register_converter('new', NewConverter)
```

3. **Add tests**:

```python
def test_new_converter():
    converter = NewConverter()
    # Test implementation
```

4. **Update documentation**:
   - Add to supported formats list
   - Add usage examples
   - Update README.md

### Adding New File Formats

1. **Add to FileFormat enum** in `base.py`:

```python
class FileFormat(str, Enum):
    # Existing formats...
    NEW_FORMAT = "newext"
```

2. **Implement conversion logic** in appropriate converter

3. **Add validation** if needed

4. **Update documentation**

### Adding UI Features

1. **Formatting** (`ui/formatting.py`): Visual output
2. **Menus** (`ui/menus.py`): Interactive selections
3. **Progress** (`ui/progress.py`): Progress indicators

Follow existing patterns in these files.

## Development Tips

### Debugging

- Use `print()` or `console.print()` for debugging
- Use Python debugger: `import pdb; pdb.set_trace()`
- Check logs and error messages

### Testing Locally

```bash
# Test single conversion
python -m src.main convert examples/test.jpg --to png

# Test batch
python -m src.main batch examples/*.jpg --to webp

# Test interactive mode
python -m src.main
```

### Common Issues

**Import errors**: Ensure you're running from project root

**Dependencies**: Make sure virtual environment is activated

**Path issues**: Use `Path` objects from `pathlib`

## Questions?

- **Open an issue** for questions
- **Check existing issues** for answers
- **Read the documentation** first

## Thank You!

Your contributions make this project better for everyone. Whether it's:
- Fixing a typo
- Reporting a bug
- Adding a feature
- Improving documentation

Every contribution matters! 🙏

---

**Happy Coding! 💻**
