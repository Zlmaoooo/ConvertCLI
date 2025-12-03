"""
Main entry point for File Converter CLI.
Supports both interactive mode and direct command mode.
"""

import typer
import sys
from pathlib import Path
from src.ui.formatting import Formatter
from src.ui.menus import MenuSystem
from src.ui.progress import ProgressTracker
from src.converters.base import ConverterFactory, FileFormat, ConversionError
from src.utils.validation import Validator, ValidationError
from src.utils.file_handler import FileHandler


def interactive_mode():
    """Run the interactive menu-driven interface."""
    Formatter.print_welcome()
    
    while True:
        try:
            # Show main menu
            choice = MenuSystem.show_main_menu()
            
            if choice == "exit":
                Formatter.print_info("Thank you for using File Converter CLI!")
                break
            
            elif choice == "formats":
                # Show supported formats
                Formatter.clear_screen()
                Formatter.print_header("Supported Formats")
                conversions = ConverterFactory.get_all_supported_conversions()
                Formatter.print_supported_formats(conversions)
                MenuSystem.show_success_and_wait("Press any key to return to main menu")
                Formatter.clear_screen()
                Formatter.print_welcome()
                continue
            
            elif choice == "single":
                # Single file conversion
                handle_single_conversion()
            
            elif choice == "batch":
                # Batch file conversion
                handle_batch_conversion()
            
            elif choice == "directory":
                # Directory conversion
                handle_directory_conversion()
            
            # Clear and show welcome again
            Formatter.clear_screen()
            Formatter.print_welcome()
            
        except KeyboardInterrupt:
            Formatter.print_info("\nOperation cancelled by user")
            break
        except Exception as e:
            Formatter.print_error(f"Unexpected error: {str(e)}")
            MenuSystem.show_error_and_wait(str(e))


def handle_single_conversion():
    """Handle single file conversion in interactive mode."""
    try:
        # Select conversion category
        category = MenuSystem.select_conversion_category()
        if category == "back":
            return
        
        # Select specific conversion
        conversion = None
        if category == "image":
            conversion = MenuSystem.select_image_conversion()
        elif category == "pdf":
            conversion = MenuSystem.select_pdf_conversion()
        elif category == "document":
            conversion = MenuSystem.select_document_conversion()
        
        if not conversion:
            return
        
        # Get input file
        input_file = MenuSystem.get_input_file()
        if not input_file or not input_file.exists():
            MenuSystem.show_error_and_wait("Invalid file path")
            return
        
        # Validate input
        try:
            Validator.validate_file_exists(input_file)
            Validator.validate_file_readable(input_file)
            Validator.validate_file_size(input_file)
        except ValidationError as e:
            MenuSystem.show_error_and_wait(str(e))
            return
        
        # Handle special case for images to PDF
        if conversion == "images_to_pdf":
            MenuSystem.show_error_and_wait("Multi-image to PDF requires batch mode")
            return
        
        from_format, to_format = conversion
        
        # Get converter
        converter = ConverterFactory.get_converter(from_format, to_format)
        if not converter:
            MenuSystem.show_error_and_wait(f"No converter available for {from_format.value} → {to_format.value}")
            return
        
        # Get output path
        default_output = input_file.with_suffix(f".{to_format.value}")
        output_file = MenuSystem.get_output_file(default_output)
        
        if not output_file:
            output_file = default_output
        
        # Check if output exists
        if output_file.exists():
            if not MenuSystem.confirm_overwrite():
                Formatter.print_info("Conversion cancelled")
                return
        
        # Get quality for image conversions
        quality = 95
        if category == "image" and to_format in [FileFormat.JPG, FileFormat.JPEG, FileFormat.WEBP]:
            quality = MenuSystem.get_quality()
        
        # Perform conversion
        Formatter.print_conversion_info(from_format.value, to_format.value, input_file.name)
        
        with ProgressTracker().track_single_file("Converting..."):
            result_path = converter.convert(
                input_file,
                output_file,
                quality=quality
            )
        
        # Show success
        file_info = FileHandler.get_file_info(result_path)
        Formatter.print_success(f"Conversion successful!")
        Formatter.print_info(f"Output: {result_path}")
        Formatter.print_info(f"Size: {file_info['size_formatted']}")
        
        MenuSystem.show_success_and_wait("Conversion completed")
        
    except ConversionError as e:
        MenuSystem.show_error_and_wait(f"Conversion failed: {str(e)}")
    except Exception as e:
        MenuSystem.show_error_and_wait(f"Error: {str(e)}")


def handle_batch_conversion():
    """Handle batch file conversion in interactive mode."""
    MenuSystem.show_error_and_wait("Batch conversion is currently only available in command mode. Use: file-converter batch <files> --to <format>")


def handle_directory_conversion():
    """Handle directory conversion in interactive mode."""
    MenuSystem.show_error_and_wait("Directory conversion is currently only available in command mode. Use: file-converter batch-dir <directory> --from <ext> --to <format>")


def main():
    """Main entry point for the File Converter CLI."""
    # Check if arguments were provided
    if len(sys.argv) > 1:
        # Command-line mode - import and use CLI
        from src.cli import app as cli_app
        cli_app()
    else:
        # No arguments - run interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
