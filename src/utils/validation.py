"""
Validation utilities for input files and parameters.
"""

from pathlib import Path
from typing import List, Optional
from src.converters.base import FileFormat


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


class Validator:
    """Validates files and conversion parameters."""
    
    # Maximum file size: 500MB
    MAX_FILE_SIZE = 500 * 1024 * 1024
    
    # Minimum file size: 1 byte
    MIN_FILE_SIZE = 1
    
    @staticmethod
    def validate_file_exists(path: Path) -> bool:
        """
        Check if file exists.
        
        Args:
            path: Path to file
            
        Returns:
            True if file exists
            
        Raises:
            ValidationError: If file doesn't exist
        """
        if not path.exists():
            raise ValidationError(f"File does not exist: {path}")
        if not path.is_file():
            raise ValidationError(f"Path is not a file: {path}")
        return True
    
    @staticmethod
    def validate_file_readable(path: Path) -> bool:
        """
        Check if file is readable.
        
        Args:
            path: Path to file
            
        Returns:
            True if file is readable
            
        Raises:
            ValidationError: If file is not readable
        """
        try:
            with open(path, 'rb') as f:
                f.read(1)
            return True
        except PermissionError:
            raise ValidationError(f"Permission denied: Cannot read file {path}")
        except Exception as e:
            raise ValidationError(f"Cannot read file {path}: {str(e)}")
    
    @staticmethod
    def validate_file_size(path: Path, max_size: Optional[int] = None) -> bool:
        """
        Check if file size is within acceptable limits.
        
        Args:
            path: Path to file
            max_size: Optional maximum size in bytes
            
        Returns:
            True if file size is valid
            
        Raises:
            ValidationError: If file size is invalid
        """
        max_size = max_size or Validator.MAX_FILE_SIZE
        file_size = path.stat().st_size
        
        if file_size < Validator.MIN_FILE_SIZE:
            raise ValidationError(f"File is empty: {path}")
        
        if file_size > max_size:
            max_mb = max_size / (1024 * 1024)
            actual_mb = file_size / (1024 * 1024)
            raise ValidationError(
                f"File too large: {actual_mb:.1f}MB (maximum: {max_mb:.1f}MB)"
            )
        
        return True
    
    @staticmethod
    def validate_format(path: Path, allowed_formats: Optional[List[str]] = None) -> bool:
        """
        Check if file format is allowed.
        
        Args:
            path: Path to file
            allowed_formats: Optional list of allowed extensions (without dot)
            
        Returns:
            True if format is valid
            
        Raises:
            ValidationError: If format is not allowed
        """
        extension = path.suffix.lower().lstrip('.')
        
        if not extension:
            raise ValidationError(f"File has no extension: {path}")
        
        if allowed_formats and extension not in allowed_formats:
            raise ValidationError(
                f"Unsupported format: .{extension} (allowed: {', '.join(allowed_formats)})"
            )
        
        return True
    
    @staticmethod
    def validate_output_path(path: Path, overwrite: bool = False) -> bool:
        """
        Check if output path is valid.
        
        Args:
            path: Path to output file
            overwrite: Whether overwriting is allowed
            
        Returns:
            True if output path is valid
            
        Raises:
            ValidationError: If output path is invalid
        """
        # Check if parent directory is writable
        parent = path.parent
        if not parent.exists():
            try:
                parent.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                raise ValidationError(f"Cannot create output directory: {str(e)}")
        
        # Check if file already exists
        if path.exists() and not overwrite:
            raise ValidationError(
                f"Output file already exists: {path} (use --overwrite to replace)"
            )
        
        # Check if we can write to the location
        try:
            # Try to create a temporary file in the directory
            test_file = parent / ".write_test"
            test_file.touch()
            test_file.unlink()
        except Exception as e:
            raise ValidationError(f"Cannot write to output directory: {str(e)}")
        
        return True
    
    @staticmethod
    def validate_conversion(from_format: str, to_format: str) -> bool:
        """
        Check if conversion between formats is supported.
        
        Args:
            from_format: Source format
            to_format: Target format
            
        Returns:
            True if conversion is supported
            
        Raises:
            ValidationError: If conversion is not supported
        """
        if from_format == to_format:
            raise ValidationError(
                f"Source and target formats are the same: {from_format}"
            )
        
        # Check if formats are valid
        try:
            from_fmt = FileFormat(from_format.lower())
            to_fmt = FileFormat(to_format.lower())
        except ValueError:
            raise ValidationError(
                f"Invalid format: {from_format} or {to_format}"
            )
        
        # Import factory to check if conversion is supported
        from src.converters.base import ConverterFactory
        
        converter = ConverterFactory.get_converter(from_fmt, to_fmt)
        if not converter:
            raise ValidationError(
                f"Conversion not supported: {from_format} to {to_format}"
            )
        
        return True
    
    @staticmethod
    def validate_batch_files(paths: List[Path]) -> bool:
        """
        Validate a batch of files.
        
        Args:
            paths: List of file paths
            
        Returns:
            True if all files are valid
            
        Raises:
            ValidationError: If any file is invalid
        """
        if not paths:
            raise ValidationError("No files provided")
        
        for path in paths:
            Validator.validate_file_exists(path)
            Validator.validate_file_readable(path)
            Validator.validate_file_size(path)
        
        return True
    
    @staticmethod
    def validate_quality(quality: int) -> bool:
        """
        Validate quality parameter (for image/PDF conversion).
        
        Args:
            quality: Quality value (1-100)
            
        Returns:
            True if quality is valid
            
        Raises:
            ValidationError: If quality is invalid
        """
        if not isinstance(quality, int):
            raise ValidationError("Quality must be an integer")
        
        if not 1 <= quality <= 100:
            raise ValidationError("Quality must be between 1 and 100")
        
        return True
    
    @staticmethod
    def validate_directory(path: Path, must_exist: bool = True) -> bool:
        """
        Validate directory path.
        
        Args:
            path: Path to directory
            must_exist: Whether directory must already exist
            
        Returns:
            True if directory is valid
            
        Raises:
            ValidationError: If directory is invalid
        """
        if must_exist:
            if not path.exists():
                raise ValidationError(f"Directory does not exist: {path}")
            if not path.is_dir():
                raise ValidationError(f"Path is not a directory: {path}")
        else:
            # Try to create directory if it doesn't exist
            try:
                path.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                raise ValidationError(f"Cannot create directory: {str(e)}")
        
        return True
    
    @staticmethod
    def get_file_format(path: Path) -> FileFormat:
        """
        Get the FileFormat enum for a file.
        
        Args:
            path: Path to file
            
        Returns:
            FileFormat enum value
            
        Raises:
            ValidationError: If format is not supported
        """
        extension = path.suffix.lower().lstrip('.')
        
        try:
            return FileFormat(extension)
        except ValueError:
            raise ValidationError(f"Unsupported file format: .{extension}")
