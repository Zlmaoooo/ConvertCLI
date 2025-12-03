"""
Document converter for Word documents and text files.
"""

from pathlib import Path
from typing import Dict
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from src.converters.base import BaseConverter, ConversionError, FileFormat


class DocumentConverter(BaseConverter):
    """Converter for document format conversions."""
    
    def __init__(self):
        """Initialize the document converter."""
        super().__init__()
        
        # Register supported conversions
        self.supported_conversions[(FileFormat.TXT, FileFormat.DOCX)] = "TXT to DOCX"
        self.supported_conversions[(FileFormat.TXT, FileFormat.PDF)] = "TXT to PDF"
        self.supported_conversions[(FileFormat.DOCX, FileFormat.TXT)] = "DOCX to TXT"
        # Note: DOCX to PDF would typically require additional libraries or MS Word
    
    def convert(
        self,
        input_path: Path,
        output_path: Path,
        **options
    ) -> Path:
        """
        Convert document from one format to another.
        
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
        if input_format == FileFormat.TXT and output_format == FileFormat.DOCX:
            return self._txt_to_docx(input_path, output_path, **options)
        elif input_format == FileFormat.TXT and output_format == FileFormat.PDF:
            return self._txt_to_pdf(input_path, output_path, **options)
        elif input_format == FileFormat.DOCX and output_format == FileFormat.TXT:
            return self._docx_to_txt(input_path, output_path, **options)
        else:
            raise ConversionError(f"Unsupported conversion: {input_format} to {output_format}")
    
    def _txt_to_docx(
        self,
        input_path: Path,
        output_path: Path,
        font_name: str = 'Arial',
        font_size: int = 11,
        **options
    ) -> Path:
        """
        Convert TXT to DOCX.
        
        Args:
            input_path: Path to input TXT
            output_path: Path to output DOCX
            font_name: Font name to use
            font_size: Font size in points
            
        Returns:
            Path to converted DOCX file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Read text file
            with open(input_path, 'r', encoding='utf-8') as f:
                text_content = f.read()
            
            # Create Word document
            doc = Document()
            
            # Add text with formatting
            paragraphs = text_content.split('\n')
            for para_text in paragraphs:
                if para_text.strip():
                    paragraph = doc.add_paragraph(para_text)
                    # Set font
                    for run in paragraph.runs:
                        run.font.name = font_name
                        run.font.size = Pt(font_size)
                else:
                    # Empty line
                    doc.add_paragraph()
            
            # Save document
            doc.save(str(output_path))
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert TXT to DOCX: {str(e)}")
    
    def _txt_to_pdf(
        self,
        input_path: Path,
        output_path: Path,
        font_name: str = 'Helvetica',
        font_size: int = 11,
        page_size: tuple = letter,
        **options
    ) -> Path:
        """
        Convert TXT to PDF.
        
        Args:
            input_path: Path to input TXT
            output_path: Path to output PDF
            font_name: Font name to use
            font_size: Font size in points
            page_size: Page size tuple
            
        Returns:
            Path to converted PDF file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Read text file
            with open(input_path, 'r', encoding='utf-8') as f:
                text_content = f.read()
            
            # Create PDF
            doc = SimpleDocTemplate(
                str(output_path),
                pagesize=page_size,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=18,
            )
            
            # Container for the 'Flowable' objects
            elements = []
            
            # Define styles
            styles = getSampleStyleSheet()
            style = ParagraphStyle(
                'CustomStyle',
                parent=styles['Normal'],
                fontName=font_name,
                fontSize=font_size,
                leading=font_size * 1.2,
            )
            
            # Add text
            paragraphs = text_content.split('\n')
            for para_text in paragraphs:
                if para_text.strip():
                    # Escape special characters for reportlab
                    para_text = para_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    p = Paragraph(para_text, style)
                    elements.append(p)
                elements.append(Spacer(1, 0.2 * inch))
            
            # Build PDF
            doc.build(elements)
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert TXT to PDF: {str(e)}")
    
    def _docx_to_txt(self, input_path: Path, output_path: Path, **options) -> Path:
        """
        Convert DOCX to TXT.
        
        Args:
            input_path: Path to input DOCX
            output_path: Path to output TXT
            
        Returns:
            Path to converted TXT file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Read DOCX
            doc = Document(str(input_path))
            
            # Extract text from all paragraphs
            text_content = []
            for paragraph in doc.paragraphs:
                text_content.append(paragraph.text)
            
            # Write to text file
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(text_content))
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to convert DOCX to TXT: {str(e)}")
    
    def create_docx_from_text(
        self,
        text: str,
        output_path: Path,
        title: str = None,
        **options
    ) -> Path:
        """
        Create a DOCX document from text string.
        
        Args:
            text: Text content
            output_path: Path to output DOCX
            title: Optional document title
            
        Returns:
            Path to created DOCX file
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            doc = Document()
            
            # Add title if provided
            if title:
                heading = doc.add_heading(title, level=1)
                heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
                doc.add_paragraph()
            
            # Add text content
            paragraphs = text.split('\n')
            for para_text in paragraphs:
                if para_text.strip():
                    doc.add_paragraph(para_text)
                else:
                    doc.add_paragraph()
            
            doc.save(str(output_path))
            
            return output_path
            
        except Exception as e:
            raise ConversionError(f"Failed to create DOCX: {str(e)}")
    
    def validate_input(self, input_path: Path) -> bool:
        """
        Validate that the input file is valid.
        
        Args:
            input_path: Path to the input file
            
        Returns:
            True if file is valid, False otherwise
        """
        try:
            suffix = input_path.suffix.lower().lstrip('.')
            
            if suffix == 'txt':
                # Try to read as text
                with open(input_path, 'r', encoding='utf-8') as f:
                    f.read(1024)  # Read first 1KB to check
                return True
            elif suffix == 'docx':
                # Try to open as DOCX
                doc = Document(str(input_path))
                return True
            else:
                return False
                
        except Exception:
            return False
    
    def get_supported_formats(self) -> Dict[str, list]:
        """
        Get supported input and output formats for document conversion.
        
        Returns:
            Dictionary with 'input' and 'output' format lists
        """
        return {
            'input': ['txt', 'docx'],
            'output': ['txt', 'docx', 'pdf']
        }
