"""
Base converter class and factory pattern for file conversions.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Optional, Type, Tuple
from enum import Enum


class ConversionError(Exception):
    """Custom exception for conversion errors."""
    pass


class FileFormat(str, Enum):
    """Supported file formats."""
    # Images
    PNG = "png"
    JPG = "jpg"
    JPEG = "jpeg"
    WEBP = "webp"
    GIF = "gif"
    BMP = "bmp"
    TIFF = "tiff"
    ICO = "ico"
    
    # PDF
    PDF = "pdf"
    
    # Documents
    DOCX = "docx"
    DOC = "doc"
    TXT = "txt"
    RTF = "rtf"
    
    # Spreadsheets
    XLSX = "xlsx"
    XLS = "xls"
    CSV = "csv"
    
    # Markup
    MD = "md"
    HTML = "html"


class BaseConverter(ABC):
    """Abstract base class for all file converters."""
    
    def __init__(self):
        """Initialize the converter."""
        self.supported_conversions: Dict[Tuple[FileFormat, FileFormat], str] = {}
    
    @abstractmethod
    def convert(
        self,
        input_path: Path,
        output_path: Path,
        **options
    ) -> Path:
        """
        Convert a file from one format to another.
        
        Args:
            input_path: Path to the input file
            output_path: Path to the output file
            **options: Additional conversion options (quality, compression, etc.)
            
        Returns:
            Path to the converted file
            
        Raises:
            ConversionError: If conversion fails
            FileNotFoundError: If input file doesn't exist
        """
        pass
    
    @abstractmethod
    def validate_input(self, input_path: Path) -> bool:
        """
        Validate that the input file can be converted.
        
        Args:
            input_path: Path to the input file
            
        Returns:
            True if file is valid, False otherwise
        """
        pass
    
    @abstractmethod
    def get_supported_formats(self) -> Dict[str, list]:
        """
        Get supported input and output formats for this converter.
        
        Returns:
            Dictionary with 'input' and 'output' format lists
        """
        pass
    
    def can_convert(self, from_format: FileFormat, to_format: FileFormat) -> bool:
        """
        Check if this converter supports the requested conversion.
        
        Args:
            from_format: Source file format
            to_format: Target file format
            
        Returns:
            True if conversion is supported
        """
        return (from_format, to_format) in self.supported_conversions
    
    def get_output_path(
        self,
        input_path: Path,
        output_path: Optional[Path],
        target_format: FileFormat
    ) -> Path:
        """
        Generate output path if not provided.
        
        Args:
            input_path: Path to input file
            output_path: Desired output path (optional)
            target_format: Target file format
            
        Returns:
            Resolved output path
        """
        if output_path:
            return output_path
        
        # Generate output path with new extension
        return input_path.with_suffix(f".{target_format.value}")


class ConverterFactory:
    """Factory for creating appropriate converters based on file formats."""
    
    _converters: Dict[str, Type[BaseConverter]] = {}
    
    @classmethod
    def register_converter(cls, converter_type: str, converter_class: Type[BaseConverter]):
        """
        Register a converter class.
        
        Args:
            converter_type: Type identifier (e.g., 'image', 'pdf', 'document')
            converter_class: Converter class to register
        """
        cls._converters[converter_type] = converter_class
    
    @classmethod
    def get_converter(
        cls,
        from_format: FileFormat,
        to_format: FileFormat
    ) -> Optional[BaseConverter]:
        """
        Get appropriate converter for the requested conversion.
        
        Args:
            from_format: Source file format
            to_format: Target file format
            
        Returns:
            Converter instance or None if no converter available
        """
        # Import converters here to avoid circular imports
        from src.converters.image_converter import ImageConverter
        from src.converters.pdf_converter import PDFConverter
        from src.converters.document_converter import DocumentConverter
        
        # Register converters if not already registered
        if not cls._converters:
            cls.register_converter('image', ImageConverter)
            cls.register_converter('pdf', PDFConverter)
            cls.register_converter('document', DocumentConverter)
        
        # Try each registered converter
        for converter_class in cls._converters.values():
            converter = converter_class()
            if converter.can_convert(from_format, to_format):
                return converter
        
        return None
    
    @classmethod
    def get_all_supported_conversions(cls) -> Dict[str, list]:
        """
        Get all supported conversions across all converters.
        
        Returns:
            Dictionary mapping converter types to their supported conversions
        """
        # Import converters
        from src.converters.image_converter import ImageConverter
        from src.converters.pdf_converter import PDFConverter
        from src.converters.document_converter import DocumentConverter
        
        # Register converters if not already registered
        if not cls._converters:
            cls.register_converter('image', ImageConverter)
            cls.register_converter('pdf', PDFConverter)
            cls.register_converter('document', DocumentConverter)
        
        all_conversions = {}
        for conv_type, converter_class in cls._converters.items():
            converter = converter_class()
            all_conversions[conv_type] = list(converter.supported_conversions.keys())
        
        return all_conversions
