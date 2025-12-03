# Usage Guide

Complete guide to using File Converter CLI.

## Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Interactive Mode](#interactive-mode)
- [Command Line Mode](#command-line-mode)
- [Conversion Types](#conversion-types)
- [Advanced Usage](#advanced-usage)
- [Tips & Best Practices](#tips--best-practices)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository:**

```bash
git clone https://github.com/yourusername/file-converter-cli.git
cd file-converter-cli
```

2. **Create virtual environment:**

```bash
python -m venv venv
```

3. **Activate virtual environment:**

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

4. **Install dependencies:**

```bash
pip install -r requirements.txt
```

5. **Verify installation:**

```bash
python -m src.main --version
```

## Quick Start

### Interactive Mode (Recommended for Beginners)

Simply run the converter without arguments:

```bash
python -m src.main
```

Follow the interactive menus to:
1. Select conversion type
2. Choose input file(s)
3. Configure options
4. View results

### Command Line Mode

Convert a single file:

```bash
python -m src.main convert input.jpg --to png
```

## Interactive Mode

Interactive mode provides a beautiful, menu-driven interface.

### Features

- **Easy Navigation**: Arrow keys to select options
- **Visual Feedback**: Progress bars and status indicators
- **Error Handling**: Clear error messages with suggestions
- **File Browsing**: Interactive file and directory selection

### Workflow

1. **Main Menu**: Choose operation type
2. **Category Selection**: Pick conversion category (Image, PDF, Document)
3. **Conversion Selection**: Select specific conversion
4. **File Selection**: Browse and select files
5. **Options**: Configure quality, output path, etc.
6. **Progress**: Watch real-time conversion progress
7. **Results**: View detailed conversion results

## Command Line Mode

Command line mode is perfect for automation, scripting, and batch processing.

### Basic Commands

#### Convert Single File

```bash
python -m src.main convert <input> --to <format> [options]
```

**Examples:**

```bash
# Convert image to different format
python -m src.main convert photo.jpg --to png

# Specify output location
python -m src.main convert photo.jpg --to png --output converted.png

# Set quality for JPEG/WebP
python -m src.main convert photo.png --to jpg --quality 90

# Overwrite existing files
python -m src.main convert photo.jpg --to png --overwrite
```

#### Batch Convert Files

```bash
python -m src.main batch <files...> --to <format> [options]
```

**Examples:**

```bash
# Convert all JPGs in current directory
python -m src.main batch *.jpg --to png

# Convert specific files
python -m src.main batch file1.jpg file2.jpg file3.jpg --to webp

# Specify output directory
python -m src.main batch *.png --to jpg --output-dir ./converted/

# Batch with quality settings
python -m src.main batch *.png --to jpg --quality 85 --overwrite
```

#### Convert Directory

```bash
python -m src.main batch-dir <directory> --from <ext> --to <format> [options]
```

**Examples:**

```bash
# Convert all PNGs in a directory
python -m src.main batch-dir ./photos/ --from png --to jpg

# Recursive conversion
python -m src.main batch-dir ./images/ --from jpg --to webp --recursive

# With output directory
python -m src.main batch-dir ./originals/ --from png --to jpg --output-dir ./compressed/
```

#### View Supported Formats

```bash
python -m src.main formats
```

#### Get File Information

```bash
python -m src.main info <file>
```

**Example:**

```bash
python -m src.main info document.pdf
```

### Command Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--to` | `-t` | Target format (required) | - |
| `--output` | `-o` | Output file/directory path | Same as input |
| `--quality` | `-q` | Quality for images/PDFs (1-100) | 95 |
| `--overwrite` | - | Overwrite existing files | False |
| `--recursive` | `-r` | Search directories recursively | False |
| `--version` | `-v` | Show version information | - |
| `--help` | - | Show help message | - |

## Conversion Types

### Image Conversions

**Supported Formats:** PNG, JPG, JPEG, WebP, GIF, BMP, TIFF, ICO

**Common Conversions:**

```bash
# PNG to JPG (reduce file size)
python -m src.main convert image.png --to jpg --quality 90

# JPG to PNG (lossless)
python -m src.main convert photo.jpg --to png

# Batch convert to WebP (modern format)
python -m src.main batch *.jpg *.png --to webp --quality 85

# Convert GIF to PNG
python -m src.main convert animation.gif --to png
```

**Quality Guidelines:**
- **95-100**: Maximum quality, larger files
- **85-94**: High quality, good compression (recommended)
- **70-84**: Medium quality, smaller files
- **Below 70**: Low quality, visible artifacts

### PDF Operations

**Supported Operations:**
- PDF → DOCX (Word)
- Images → PDF
- Multiple images → Single PDF

**Examples:**

```bash
# PDF to Word document
python -m src.main convert document.pdf --to docx

# Image to PDF
python -m src.main convert scan.jpg --to pdf

# Multiple images to single PDF (batch mode)
python -m src.main batch page1.jpg page2.jpg page3.jpg --to pdf --output document.pdf
```

### Document Conversions

**Supported Formats:** TXT, DOCX, PDF

**Examples:**

```bash
# Text to Word document
python -m src.main convert notes.txt --to docx

# Text to PDF
python -m src.main convert readme.txt --to pdf

# Word to plain text
python -m src.main convert document.docx --to txt
```

## Advanced Usage

### Scripting & Automation

**PowerShell Script Example:**

```powershell
# Convert all images in subdirectories
Get-ChildItem -Path "C:\Photos" -Recurse -Include *.jpg | ForEach-Object {
    python -m src.main convert $_.FullName --to webp --quality 85 --overwrite
}
```

**Batch File Example:**

```batch
@echo off
for %%f in (*.png) do (
    python -m src.main convert "%%f" --to jpg --quality 90
)
```

### Integration with Other Tools

**Example: Convert and upload to cloud**

```powershell
# Convert and upload
python -m src.main convert large-image.png --to webp --quality 80 --output optimized.webp
aws s3 cp optimized.webp s3://my-bucket/images/
```

### Error Handling in Scripts

```powershell
python -m src.main convert input.jpg --to png
if ($LASTEXITCODE -eq 0) {
    Write-Host "Conversion successful"
} else {
    Write-Host "Conversion failed"
    exit 1
}
```

## Tips & Best Practices

### File Formats

**When to use each format:**

- **PNG**: Screenshots, logos, images with transparency, lossless quality
- **JPG**: Photos, images with many colors, when smaller size is important
- **WebP**: Modern web images, great quality-to-size ratio
- **GIF**: Simple animations (limited colors)
- **PDF**: Documents, printable files, forms
- **DOCX**: Editable documents, reports

### Quality Settings

**Image Quality Recommendations:**

- **Web Images**: 80-85 quality WebP or 85-90 quality JPG
- **Print Images**: 95-100 quality
- **Thumbnails**: 70-80 quality
- **Social Media**: 85-90 quality

### Performance Tips

1. **Batch Processing**: Use batch commands instead of converting one by one
2. **Parallel Processing**: Process multiple independent conversions in parallel
3. **Output Directory**: Use `--output-dir` to organize converted files
4. **Quality vs Size**: Balance quality settings based on use case

### Common Issues

**Problem: "File too large" error**
- **Solution**: Maximum file size is 500MB. Split large PDFs or compress images first

**Problem: "Permission denied" error**
- **Solution**: Check file permissions, ensure file isn't open in another program

**Problem: "Conversion not supported" error**
- **Solution**: Run `python -m src.main formats` to see all supported conversions

**Problem: Poor output quality**
- **Solution**: Increase `--quality` setting (default is 95)

## Getting Help

- **Built-in Help**: `python -m src.main --help`
- **Command Help**: `python -m src.main convert --help`
- **GitHub Issues**: Report bugs or request features
- **Documentation**: Check README.md and CONTRIBUTING.md

## Next Steps

- Explore all conversion types with `python -m src.main formats`
- Try interactive mode for a guided experience
- Set up scripts for repetitive conversion tasks
- Contribute to the project (see CONTRIBUTING.md)

---

**Happy Converting! 🔄**
