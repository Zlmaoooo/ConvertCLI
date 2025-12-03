"""
Interactive menus using Questionary.
"""

import questionary
from questionary import Choice
from pathlib import Path
from typing import List, Optional, Tuple
from src.converters.base import FileFormat


class MenuSystem:
    """Handles interactive menu navigation."""
    
    # Menu style configuration
    STYLE = questionary.Style([
        ('qmark', 'fg:#00FFFF bold'),       # Question mark - cyan
        ('question', 'bold'),                # Question text
        ('answer', 'fg:#00FF00 bold'),       # Selected answer - green
        ('pointer', 'fg:#00FFFF bold'),      # Selection pointer - cyan
        ('highlighted', 'fg:#00FFFF bold'),  # Highlighted choice - cyan
        ('selected', 'fg:#00FF00'),          # Selected items - green
        ('separator', 'fg:#666666'),         # Separators - gray
        ('instruction', 'fg:#888888'),       # Instructions - light gray
    ])
    
    @staticmethod
    def show_main_menu() -> str:
        """
        Show main menu and get user choice.
        
        Returns:
            Selected menu option
        """
        choices = [
            Choice("🔄 Convert a single file", value="single"),
            Choice("📦 Batch convert multiple files", value="batch"),
            Choice("📁 Convert all files in a directory", value="directory"),
            Choice("ℹ️  View supported formats", value="formats"),
            Choice("❌ Exit", value="exit"),
        ]
        
        return questionary.select(
            "What would you like to do?",
            choices=choices,
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def select_conversion_category() -> str:
        """
        Select conversion category (image, PDF, document, etc.).
        
        Returns:
            Selected category
        """
        choices = [
            Choice("🖼️  Image Conversions", value="image"),
            Choice("📄 PDF Operations", value="pdf"),
            Choice("📝 Document Conversions", value="document"),
            Choice("🔙 Back to main menu", value="back"),
        ]
        
        return questionary.select(
            "Select conversion type:",
            choices=choices,
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def select_image_conversion() -> Optional[Tuple[FileFormat, FileFormat]]:
        """
        Select image conversion type.
        
        Returns:
            Tuple of (from_format, to_format) or None if back
        """
        choices = [
            Choice("PNG → JPG", value=(FileFormat.PNG, FileFormat.JPG)),
            Choice("JPG → PNG", value=(FileFormat.JPG, FileFormat.PNG)),
            Choice("PNG → WebP", value=(FileFormat.PNG, FileFormat.WEBP)),
            Choice("JPG → WebP", value=(FileFormat.JPG, FileFormat.WEBP)),
            Choice("WebP → PNG", value=(FileFormat.WEBP, FileFormat.PNG)),
            Choice("WebP → JPG", value=(FileFormat.WEBP, FileFormat.JPG)),
            Choice("GIF → PNG", value=(FileFormat.GIF, FileFormat.PNG)),
            Choice("BMP → PNG", value=(FileFormat.BMP, FileFormat.PNG)),
            Choice("TIFF → PNG", value=(FileFormat.TIFF, FileFormat.PNG)),
            Choice("🔙 Back", value="back"),
        ]
        
        result = questionary.select(
            "Choose image conversion:",
            choices=choices,
            style=MenuSystem.STYLE
        ).ask()
        
        return None if result == "back" else result
    
    @staticmethod
    def select_pdf_conversion() -> Optional[Tuple[FileFormat, FileFormat]]:
        """
        Select PDF conversion type.
        
        Returns:
            Tuple of (from_format, to_format) or None if back
        """
        choices = [
            Choice("PDF → DOCX (Word)", value=(FileFormat.PDF, FileFormat.DOCX)),
            Choice("Images → PDF (merge)", value="images_to_pdf"),
            Choice("PNG → PDF", value=(FileFormat.PNG, FileFormat.PDF)),
            Choice("JPG → PDF", value=(FileFormat.JPG, FileFormat.PDF)),
            Choice("🔙 Back", value="back"),
        ]
        
        result = questionary.select(
            "Choose PDF operation:",
            choices=choices,
            style=MenuSystem.STYLE
        ).ask()
        
        return None if result == "back" else result
    
    @staticmethod
    def select_document_conversion() -> Optional[Tuple[FileFormat, FileFormat]]:
        """
        Select document conversion type.
        
        Returns:
            Tuple of (from_format, to_format) or None if back
        """
        choices = [
            Choice("TXT → DOCX", value=(FileFormat.TXT, FileFormat.DOCX)),
            Choice("TXT → PDF", value=(FileFormat.TXT, FileFormat.PDF)),
            Choice("DOCX → TXT", value=(FileFormat.DOCX, FileFormat.TXT)),
            Choice("🔙 Back", value="back"),
        ]
        
        result = questionary.select(
            "Choose document conversion:",
            choices=choices,
            style=MenuSystem.STYLE
        ).ask()
        
        return None if result == "back" else result
    
    @staticmethod
    def get_input_file() -> Optional[Path]:
        """
        Prompt for input file path.
        
        Returns:
            Path to input file or None if cancelled
        """
        file_path = questionary.path(
            "Enter the path to the input file:",
            only_files=True,
            style=MenuSystem.STYLE
        ).ask()
        
        if file_path:
            return Path(file_path)
        return None
    
    @staticmethod
    def get_output_file(default_path: Optional[Path] = None) -> Optional[Path]:
        """
        Prompt for output file path.
        
        Args:
            default_path: Default output path
            
        Returns:
            Path to output file or None if using default
        """
        default_str = str(default_path) if default_path else ""
        
        use_default = questionary.confirm(
            f"Use default output path? ({default_str})",
            default=True,
            style=MenuSystem.STYLE
        ).ask()
        
        if use_default:
            return default_path
        
        file_path = questionary.text(
            "Enter the output file path:",
            default=default_str,
            style=MenuSystem.STYLE
        ).ask()
        
        if file_path:
            return Path(file_path)
        return None
    
    @staticmethod
    def get_directory() -> Optional[Path]:
        """
        Prompt for directory path.
        
        Returns:
            Path to directory or None if cancelled
        """
        dir_path = questionary.path(
            "Enter the directory path:",
            only_directories=True,
            style=MenuSystem.STYLE
        ).ask()
        
        if dir_path:
            return Path(dir_path)
        return None
    
    @staticmethod
    def get_file_pattern() -> str:
        """
        Prompt for file pattern (glob).
        
        Returns:
            File pattern string
        """
        return questionary.text(
            "Enter file pattern (e.g., *.png, *.jpg):",
            default="*.*",
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def get_quality() -> int:
        """
        Prompt for image quality.
        
        Returns:
            Quality value (1-100)
        """
        quality_str = questionary.text(
            "Enter image quality (1-100):",
            default="95",
            validate=lambda x: x.isdigit() and 1 <= int(x) <= 100,
            style=MenuSystem.STYLE
        ).ask()
        
        return int(quality_str)
    
    @staticmethod
    def confirm_overwrite() -> bool:
        """
        Confirm overwriting existing files.
        
        Returns:
            True if user confirms overwrite
        """
        return questionary.confirm(
            "Output file exists. Overwrite?",
            default=False,
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def confirm_batch_processing(file_count: int) -> bool:
        """
        Confirm batch processing of multiple files.
        
        Args:
            file_count: Number of files to process
            
        Returns:
            True if user confirms
        """
        return questionary.confirm(
            f"Process {file_count} file(s)?",
            default=True,
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def show_error_and_wait(message: str) -> None:
        """
        Show error message and wait for user acknowledgment.
        
        Args:
            message: Error message to display
        """
        questionary.press_any_key_to_continue(
            message=f"Error: {message}\nPress any key to continue...",
            style=MenuSystem.STYLE
        ).ask()
    
    @staticmethod
    def show_success_and_wait(message: str) -> None:
        """
        Show success message and wait for user acknowledgment.
        
        Args:
            message: Success message to display
        """
        questionary.press_any_key_to_continue(
            message=f"{message}\nPress any key to continue...",
            style=MenuSystem.STYLE
        ).ask()
