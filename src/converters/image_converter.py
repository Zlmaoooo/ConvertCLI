"""
Image converter using Pillow for various image format conversions.
"""

from pathlib import Path
from typing import Dict, Optional
from PIL import Image, ImageFile
from src.converters.base import BaseConverter, ConversionError, FileFormat

# Allow loading of truncated images
ImageFile.LOAD_TRUNCATED_IMAGES = True


class ImageConverter(BaseConverter):
    """Converter for image format conversions using Pillow."""
    
    def __init__(self):
        """Initialize the image converter."""
        super().__init__()
        
        # Define supported image formats
        image_formats = [
            FileFormat.PNG,
            FileFormat.JPG,
            FileFormat.JPEG,
            FileFormat.WEBP,
            FileFormat.GIF,
            FileFormat.BMP,
            FileFormat.TIFF,
            FileFormat.ICO,
        ]
        
        # Register all possible image-to-image conversions
        for from_fmt in image_formats:
            for to_fmt in image_formats:
                if from_fmt != to_fmt:
                    self.supported_conversions[(from_fmt, to_fmt)] = f"{from_fmt.value} to {to_fmt.value}"
    
    def convert(
        self,
        input_path: Path,
        output_path: Path,
        quality: int = 95,
        optimize: bool = True,
        **options
    ) -> Path:
        """
        Convert an image from one format to another.
        
        Args:
            input_path: Path to the input image
            output_path: Path to the output image
            quality: Image quality (1-100, for JPEG/WebP)
            optimize: Optimize output file size
            **options: Additional Pillow options
            
        Returns:
            Path to the converted image
            
        Raises:
            ConversionError: If conversion fails
            FileNotFoundError: If input file doesn't exist
        """
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        
        if not self.validate_input(input_path):
            raise ConversionError(f"Invalid or corrupted image file: {input_path}")
        
        try:
            # Open the image
            with Image.open(input_path) as img:
                # Convert RGBA to RGB for formats that don't support transparency
                output_format = output_path.suffix.lower().lstrip('.')
                if output_format in ['jpg', 'jpeg'] and img.mode in ['RGBA', 'LA', 'P']:
                    # Create white background
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    rgb_img.paste(img, mask=img.split()[-1] if img.mode in ['RGBA', 'LA'] else None)
                    img = rgb_img
                
                # Convert palette images to RGB for better compatibility
                if img.mode == 'P' and output_format not in ['gif', 'png']:
                    img = img.convert('RGB')
                
                # Prepare save options
                save_kwargs = {'optimize': optimize}
                
                # Add format-specific options
                if output_format in ['jpg', 'jpeg']:
                    save_kwargs['quality'] = quality
                    save_kwargs['progressive'] = True
                elif output_format == 'webp':
                    save_kwargs['quality'] = quality
                    save_kwargs['method'] = 6  # Best compression
                elif output_format == 'png':
                    save_kwargs['compress_level'] = 9 if optimize else 6
                elif output_format == 'gif':
                    # GIF specific handling
                    if img.mode not in ['P', 'L', 'RGB', 'RGBA']:
                        img = img.convert('RGB')
                
                # Ensure output directory exists
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Save the converted image
                img.save(output_path, **save_kwargs, **options)
                
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert {input_path.name}: {str(e)}")
    
    def validate_input(self, input_path: Path) -> bool:
        """
        Validate that the input file is a valid image.
        
        Args:
            input_path: Path to the input file
            
        Returns:
            True if file is a valid image, False otherwise
        """
        try:
            with Image.open(input_path) as img:
                img.verify()
            return True
        except Exception:
            return False
    
    def get_supported_formats(self) -> Dict[str, list]:
        """
        Get supported input and output formats for image conversion.
        
        Returns:
            Dictionary with 'input' and 'output' format lists
        """
        formats = ['png', 'jpg', 'jpeg', 'webp', 'gif', 'bmp', 'tiff', 'ico']
        return {
            'input': formats,
            'output': formats
        }
    
    def resize_image(
        self,
        input_path: Path,
        output_path: Path,
        width: Optional[int] = None,
        height: Optional[int] = None,
        maintain_aspect: bool = True,
        **options
    ) -> Path:
        """
        Resize an image.
        
        Args:
            input_path: Path to the input image
            output_path: Path to the output image
            width: Target width (optional)
            height: Target height (optional)
            maintain_aspect: Maintain aspect ratio
            **options: Additional options
            
        Returns:
            Path to the resized image
        """
        if not width and not height:
            raise ValueError("Either width or height must be specified")
        
        try:
            with Image.open(input_path) as img:
                if maintain_aspect:
                    if width and not height:
                        # Calculate height maintaining aspect ratio
                        aspect = img.height / img.width
                        height = int(width * aspect)
                    elif height and not width:
                        # Calculate width maintaining aspect ratio
                        aspect = img.width / img.height
                        width = int(height * aspect)
                
                resized = img.resize((width, height), Image.Resampling.LANCZOS)
                
                # Ensure output directory exists
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                resized.save(output_path, **options)
                
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to resize {input_path.name}: {str(e)}")
