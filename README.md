# 🔄 ConvertCLI

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

**A powerful, beautiful, and free command-line file converter built with Python**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

---

## 🎯 Motivation

In today's digital workflow, we constantly need to convert files between different formats - images for web optimization, documents for compatibility, PDFs for sharing. Most existing solutions are either:

- 💸 **Expensive** - Requiring paid subscriptions or licenses
- 🌐 **Online-only** - Compromising privacy and requiring internet
- 🖱️ **GUI-dependent** - Not suitable for automation or scripting
- ⚠️ **Limited** - Supporting only a few formats or lacking batch processing

**ConvertCLI** was born from the need for a **free**, **open-source**, **terminal-based** file converter that:
- Respects your privacy (all conversions happen locally)
- Works offline (no internet required)
- Supports automation (perfect for scripts and CI/CD)
- Handles batch operations (convert hundreds of files at once)
- Looks beautiful (modern terminal UI with rich formatting)
- Is easy to use (interactive mode for beginners, CLI for power users)

## ✨ Features

### 🎨 Multiple Conversion Types

- **Image Conversions** (56+ combinations)
  - PNG ↔ JPG ↔ WebP ↔ GIF ↔ BMP ↔ TIFF ↔ ICO
  - Quality control for lossy formats
  - Transparency preservation

- **PDF Operations** (6 combinations)
  - Images → PDF (PNG, JPG, WebP, BMP, TIFF, GIF)
  - PDF → DOCX (with fallback)

- **Document Conversions** (3 combinations)
  - TXT ↔ DOCX ↔ PDF
  - Formatting preservation

### 🚀 Powerful Features

- ⚡ **Batch Processing** - Convert multiple files simultaneously
- 📁 **Directory Operations** - Process entire folders recursively
- 🎯 **Quality Control** - Adjustable quality settings (1-100)
- 🔄 **Smart Output** - Automatic output naming or custom paths
- 🛡️ **Safety First** - Overwrite protection by default
- 📊 **Progress Tracking** - Real-time progress bars and statistics
- 🎨 **Beautiful UI** - Rich terminal formatting with colors and icons
- 🖥️ **Dual Modes** - Interactive menu or command-line interface

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Quick Install

```bash
# Clone the repository
git clone https://github.com/Zlmaoooo/ConvertCLI.git
cd ConvertCLI

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\Activate.ps1
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Windows PowerShell Note

If you encounter an execution policy error on Windows:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 🚀 Usage

### Interactive Mode (Recommended for Beginners)

Simply run without arguments to launch the interactive menu:

```bash
python -m src.main
```

You'll be greeted with a beautiful menu to guide you through:
1. Choose conversion type (image, PDF, document)
2. Select input file(s) or directory
3. Choose output format
4. Configure quality and options
5. Start conversion!

### Command-Line Mode (For Power Users)

#### Convert Single File

```bash
# Basic conversion
python -m src.main convert input.png --to jpg

# With custom output path
python -m src.main convert photo.jpg --to webp --output optimized.webp

# With quality control
python -m src.main convert image.png --to jpg --quality 85

# Overwrite existing files
python -m src.main convert file.bmp --to png --overwrite
```

#### Batch Convert Multiple Files

```bash
# Convert specific files
python -m src.main batch file1.png file2.png file3.png --to jpg

# With custom output directory
python -m src.main batch *.png --to webp --output-dir ./converted/

# With quality settings
python -m src.main batch photos/*.jpg --to png --quality 90
```

#### Convert Entire Directory

```bash
# Convert all PNG files in a directory
python -m src.main batch-dir ./images --from png --to jpg

# Recursive directory search
python -m src.main batch-dir ./photos --from jpg --to webp --recursive

# Custom output directory
python -m src.main batch-dir ./input --from png --to jpg --output-dir ./output
```

#### View Supported Formats

```bash
# Display all supported conversions
python -m src.main formats
```

#### Get File Information

```bash
# View detailed file info
python -m src.main info myfile.png
```

#### Check Version

```bash
python -m src.main version
```

## 📋 Supported Formats

### Images
PNG, JPG/JPEG, WebP, GIF, BMP, TIFF, ICO

### Documents
TXT, DOCX, PDF

### Total Conversions
**65+ conversion combinations** supported out of the box!

Run `python -m src.main formats` to see the complete list.

## 🎨 Screenshots

### Interactive Mode
```
╔══════════════════════════════════════════════════════════╗
║           🎨 File Converter CLI v1.0.0                  ║
║                                                          ║
║  What would you like to do?                             ║
║                                                          ║
║  ▸ 🖼️  Convert Images                                    ║
║    📄 Convert Documents                                  ║
║    📑 Convert PDFs                                       ║
║    📁 Batch Convert Directory                            ║
║    ℹ️  View Supported Formats                            ║
║    ❌ Exit                                               ║
╚══════════════════════════════════════════════════════════╝
```

### Conversion Output
```
Converting photo.png from PNG → JPG
⠋ Converting...
✓ Converted successfully: photo.jpg
Output size: 245.3 KB
```

### Batch Summary
```
╭─────────────── Batch Conversion Summary ────────────────╮
│ Total Files:     25                                      │
│ ✓ Successful:    23                                      │
│ ✗ Failed:         2                                      │
│ ⏱️  Duration:     3.5s                                    │
│ 📊 Success Rate: 92%                                     │
╰─────────────────────────────────────────────────────────╯
```

## 🏗️ Project Structure

```
ConvertCLI/
├── src/
│   ├── main.py              # Entry point
│   ├── cli.py               # Command-line interface
│   ├── converters/          # Conversion engines
│   │   ├── base.py          # Base converter & factory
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
├── docs/                    # Documentation
│   ├── USAGE.md
│   ├── CONTRIBUTING.md
│   └── QUICKSTART.md
├── examples/                # Example files
├── tests/                   # Unit tests (coming soon)
├── requirements.txt         # Python dependencies
├── pyproject.toml          # Project configuration
└── README.md               # You are here!
```

## 🛠️ Technologies Used

- **[Typer](https://typer.tiangolo.com/)** - Modern CLI framework with type hints
- **[Rich](https://rich.readthedocs.io/)** - Beautiful terminal formatting
- **[Questionary](https://questionary.readthedocs.io/)** - Interactive prompts
- **[Pillow](https://pillow.readthedocs.io/)** - Image processing
- **[pypdf](https://pypdf.readthedocs.io/)** - PDF manipulation
- **[python-docx](https://python-docx.readthedocs.io/)** - Word document handling
- **[ReportLab](https://www.reportlab.com/)** - PDF generation

## 📚 Documentation

- **[Quick Start Guide](docs/QUICKSTART.md)** - Get started in 5 minutes
- **[Usage Guide](docs/USAGE.md)** - Comprehensive usage examples
- **[Contributing Guide](docs/CONTRIBUTING.md)** - How to contribute
- **[Developer Notes](DEV_NOTES.md)** - Technical details

## 🤝 Contributing

Contributions are welcome! Whether it's:

- 🐛 Bug reports
- 💡 Feature requests
- 📝 Documentation improvements
- 🔧 Code contributions

Please read our [Contributing Guide](docs/CONTRIBUTING.md) for details.

### Quick Contribution Steps

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Thanks to all the amazing open-source libraries that made this possible
- Inspired by the need for a free, privacy-respecting file converter
- Built with ❤️ for the developer community

## 🔮 Roadmap

- [ ] Add audio/video conversion support
- [ ] Implement advanced PDF operations (merge, split, rotate)
- [ ] Add Excel/CSV conversion
- [ ] Create GUI version
- [ ] Add compression options
- [ ] Support for archive formats (ZIP, RAR)
- [ ] Cloud storage integration (optional)
- [ ] Docker containerization
- [ ] Pre-built executables for Windows/Mac/Linux

## 📞 Support

- 📫 **Issues**: [GitHub Issues](https://github.com/Zlmaoooo/ConvertCLI/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Zlmaoooo/ConvertCLI/discussions)
- ⭐ **Star this repo** if you find it useful!

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/Zlmaoooo/ConvertCLI?style=social)
![GitHub forks](https://img.shields.io/github/forks/Zlmaoooo/ConvertCLI?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/Zlmaoooo/ConvertCLI?style=social)

---

<div align="center">

**Made with ❤️ by [Zlmaoooo](https://github.com/Zlmaoooo)**

If this project helped you, consider giving it a ⭐!

</div>
