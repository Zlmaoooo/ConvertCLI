# Quick Start Guide

Get up and running with File Converter CLI in 5 minutes!

## Installation

```powershell
# 1. Clone the repository
git clone https://github.com/yourusername/file-converter-cli.git
cd file-converter-cli

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt
```

## First Conversion

### Try Interactive Mode

```powershell
python -m src.main
```

Follow the menus to convert your first file!

### Try Command Line

```powershell
# Convert an image
python -m src.main convert photo.jpg --to png

# Batch convert all JPGs
python -m src.main batch *.jpg --to webp

# See all options
python -m src.main --help
```

## Common Examples

```powershell
# Image conversions
python -m src.main convert image.png --to jpg --quality 90
python -m src.main convert photo.jpg --to webp

# PDF operations
python -m src.main convert document.pdf --to docx
python -m src.main convert scan.jpg --to pdf

# Document conversions
python -m src.main convert notes.txt --to pdf
python -m src.main convert report.docx --to txt

# Batch processing
python -m src.main batch *.png --to jpg --output-dir ./converted/
python -m src.main batch-dir ./photos/ --from jpg --to webp
```

## What's Supported?

View all supported conversions:

```powershell
python -m src.main formats
```

## Need Help?

- **Full documentation**: Check `docs/USAGE.md`
- **Contributing**: See `docs/CONTRIBUTING.md`
- **Issues**: Visit GitHub Issues
- **Built-in help**: `python -m src.main --help`

Happy converting! 🔄
