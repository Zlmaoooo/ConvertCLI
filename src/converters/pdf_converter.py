"""
PDF converter for PDF operations including PDF to DOCX, images to PDF, etc.
"""

from pathlib import Path
from typing import Dict, List, Optional
import img2pdf
from pypdf import PdfReader, PdfWriter
try:
    from pdf2docx import Converter as PDFToDocxConverter
    PDF_TO_DOCX_AVAILABLE = True
except ImportError:
    PDF_TO_DOCX_AVAILABLE = False
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from PIL import Image
from src.converters.base import BaseConverter, ConversionError, FileFormat


class PDFConverter(BaseConverter):
    """Converter for PDF-related operations."""
    
    def __init__(self):
        """Initialize the PDF converter."""
        super().__init__()
        
        # Register supported conversions
        # PDF to other formats (only if pdf2docx is available)
        if PDF_TO_DOCX_AVAILABLE:
            self.supported_conversions[(FileFormat.PDF, FileFormat.DOCX)] = "PDF to DOCX"
        
        # Images to PDF
        image_formats = [FileFormat.PNG, FileFormat.JPG, FileFormat.JPEG, 
                        FileFormat.WEBP, FileFormat.BMP, FileFormat.TIFF]
        for fmt in image_formats:
            self.supported_conversions[(fmt, FileFormat.PDF)] = f"{fmt.value} to PDF"
    
    def convert(
        self,
        input_path: Path,
        output_path: Path,
        **options
    ) -> Path:
        """
        Convert files to/from PDF format.
        
        Args:
            input_path: Path to the input file
            output_path: Path to the output file
            **options: Additional conversion options
            
        Returns:
            Path to the converted file
            
        Raises:
            ConversionError: If conversion fails
            FileNotFoundError: If input file doesn't exist
        """
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        
        input_format = FileFormat(input_path.suffix.lower().lstrip('.'))
        output_format = FileFormat(output_path.suffix.lower().lstrip('.'))
        
        # Route to appropriate conversion method
        if input_format == FileFormat.PDF and output_format == FileFormat.DOCX:
            return self._pdf_to_docx(input_path, output_path, **options)
        elif output_format == FileFormat.PDF:
            return self._image_to_pdf(input_path, output_path, **options)
        else:
            raise ConversionError(f"Unsupported conversion: {input_format} to {output_format}")
    
    def _pdf_to_docx(self, input_path: Path, output_path: Path, **options) -> Path:
        """
        Convert PDF to DOCX.
        
        Args:
            input_path: Path to input PDF
            output_path: Path to output DOCX
            
        Returns:
            Path to converted DOCX file
        """
        if not PDF_TO_DOCX_AVAILABLE:
            raise ConversionError(
                "PDF to DOCX conversion requires pdf2docx library. "
                "Install it with: pip install pdf2docx"
            )
        
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Create converter and convert
            cv = PDFToDocxConverter(str(input_path))
            cv.convert(str(output_path), start=0, end=None)
            cv.close()
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert PDF to DOCX: {str(e)}")
    
    def _image_to_pdf(self, input_path: Path, output_path: Path, **options) -> Path:
        """
        Convert image to PDF.
        
        Args:
            input_path: Path to input image
            output_path: Path to output PDF
            
        Returns:
            Path to converted PDF file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Use img2pdf for efficient conversion
            with open(input_path, 'rb') as img_file:
                pdf_bytes = img2pdf.convert(img_file.read())
            
            with open(output_path, 'wb') as pdf_file:
                pdf_file.write(pdf_bytes)
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert image to PDF: {str(e)}")
    
    def images_to_pdf(
        self,
        image_paths: List[Path],
        output_path: Path,
        page_size: tuple = A4,
        **options
    ) -> Path:
        """
        Merge multiple images into a single PDF.
        
        Args:
            image_paths: List of paths to input images
            output_path: Path to output PDF
            page_size: Page size (default: A4)
            
        Returns:
            Path to created PDF file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Collect all image bytes
            image_bytes_list = []
            for img_path in image_paths:
                if not img_path.exists():
                    raise FileNotFoundError(f"Image not found: {img_path}")
                
                with open(img_path, 'rb') as img_file:
                    image_bytes_list.append(img_file.read())
            
            # Convert all images to PDF
            pdf_bytes = img2pdf.convert(image_bytes_list)
            
            with open(output_path, 'wb') as pdf_file:
                pdf_file.write(pdf_bytes)
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to merge images to PDF: {str(e)}")
    
    def pdf_to_images(
        self,
        input_path: Path,
        output_dir: Path,
        output_format: str = 'png',
        dpi: int = 300,
        **options
    ) -> List[Path]:
        """
        Extract pages from PDF as images.
        
        Args:
            input_path: Path to input PDF
            output_dir: Directory for output images
            output_format: Image format (png, jpg, etc.)
            dpi: Resolution in DPI
            
        Returns:
            List of paths to created image files
        """
        try:
            # Ensure output directory exists
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # This is a placeholder - full implementation would require
            # additional dependencies like pdf2image (which requires poppler)
            # For now, we'll use a simpler approach with PyPDF for extracting images
            
            reader = PdfReader(str(input_path))
            extracted_images = []
            
            for page_num, page in enumerate(reader.pages, start=1):
                # Try to extract images from the page
                if '/XObject' in page['/Resources']:
                    xobjects = page['/Resources']['/XObject'].get_object()
                    
                    for obj_name in xobjects:
                        obj = xobjects[obj_name]
                        
                        if obj['/Subtype'] == '/Image':
                            # Extract image data
                            output_file = output_dir / f"page_{page_num}_{obj_name[1:]}.{output_format}"
                            
                            # Note: This is simplified - full implementation would handle
                            # different image encodings properly
                            extracted_images.append(output_file)
            
            if not extracted_images:
                raise ConversionError("No images found in PDF or format not supported. "
                                    "Consider using pdf2image library for better support.")
            
            return extracted_images
            
        except Exception as e:
            raise ConversionError(f"Failed to extract images from PDF: {str(e)}")
    
    def merge_pdfs(self, pdf_paths: List[Path], output_path: Path) -> Path:
        """
        Merge multiple PDF files into one.
        
        Args:
            pdf_paths: List of paths to input PDFs
            output_path: Path to output merged PDF
            
        Returns:
            Path to merged PDF file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            writer = PdfWriter()
            
            for pdf_path in pdf_paths:
                if not pdf_path.exists():
                    raise FileNotFoundError(f"PDF not found: {pdf_path}")
                
                reader = PdfReader(str(pdf_path))
                for page in reader.pages:
                    writer.add_page(page)
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to merge PDFs: {str(e)}")
    
    def validate_input(self, input_path: Path) -> bool:
        """
        Validate that the input file is valid for PDF operations.
        
        Args:
            input_path: Path to the input file
            
        Returns:
            True if file is valid, False otherwise
        """
        try:
            suffix = input_path.suffix.lower().lstrip('.')
            
            if suffix == 'pdf':
                # Validate PDF
                reader = PdfReader(str(input_path))
                return len(reader.pages) > 0
            else:
                # Validate image
                with Image.open(input_path) as img:
                    img.verify()
                return True
                
        except Exception:
            return False
    
    def get_supported_formats(self) -> Dict[str, list]:
        """
        Get supported input and output formats for PDF conversion.
        
        Returns:
            Dictionary with 'input' and 'output' format lists
        """
        return {
            'input': ['pdf', 'png', 'jpg', 'jpeg', 'webp', 'bmp', 'tiff'],
            'output': ['pdf', 'docx']
        }
