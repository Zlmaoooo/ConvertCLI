"""
CLI interface using Typer for command-line operations.
"""

import typer
from pathlib import Path
from typing import Optional, List
from rich.console import Console
from src.converters.base import ConverterFactory, FileFormat, ConversionError
from src.utils.validation import Validator, ValidationError
from src.utils.file_handler import FileHandler
from src.utils.batch_processor import BatchProcessor, BatchStatus
from src.ui.formatting import Formatter
from src.ui.progress import ProgressTracker

console = Console()
app = typer.Typer(help="File Converter CLI - Convert files between different formats")


@app.command()
def convert(
    input_file: Path = typer.Argument(..., help="Input file path"),
    to: str = typer.Option(..., "--to", "-t", help="Target format (e.g., pdf, jpg, png)"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path"),
    quality: int = typer.Option(95, "--quality", "-q", help="Quality for image/PDF (1-100)"),
    overwrite: bool = typer.Option(False, "--overwrite", help="Overwrite existing files"),
):
    """Convert a single file to another format."""
    try:
        # Validate input
        Validator.validate_file_exists(input_file)
        Validator.validate_file_readable(input_file)
        Validator.validate_file_size(input_file)
        Validator.validate_quality(quality)
        
        # Get formats
        from_format = Validator.get_file_format(input_file)
        to_format = FileFormat(to.lower())
        
        # Validate conversion
        Validator.validate_conversion(from_format.value, to_format.value)
        
        # Get converter
        converter = ConverterFactory.get_converter(from_format, to_format)
        if not converter:
            Formatter.print_error(f"No converter available for {from_format.value} → {to_format.value}")
            raise typer.Exit(1)
        
        # Determine output path
        if not output:
            output = input_file.with_suffix(f".{to_format.value}")
        
        # Validate output
        Validator.validate_output_path(output, overwrite=overwrite)
        
        # Perform conversion
        Formatter.print_conversion_info(from_format.value, to_format.value, input_file.name)
        
        with ProgressTracker().track_single_file("Converting..."):
            result_path = converter.convert(
                input_file,
                output,
                quality=quality
            )
        
        # Show success
        Formatter.print_success(f"Converted successfully: {result_path}")
        
        # Show file info
        file_info = FileHandler.get_file_info(result_path)
        console.print(f"[dim]Output size:[/dim] {file_info['size_formatted']}")
        
    except ValidationError as e:
        Formatter.print_error(str(e))
        raise typer.Exit(1)
    except ConversionError as e:
        Formatter.print_error(f"Conversion failed: {str(e)}")
        raise typer.Exit(1)
    except Exception as e:
        Formatter.print_error(f"Unexpected error: {str(e)}")
        raise typer.Exit(1)


@app.command()
def batch(
    files: List[Path] = typer.Argument(..., help="Input files (glob patterns supported)"),
    to: str = typer.Option(..., "--to", "-t", help="Target format"),
    output_dir: Optional[Path] = typer.Option(None, "--output-dir", "-o", help="Output directory"),
    quality: int = typer.Option(95, "--quality", "-q", help="Quality for image/PDF (1-100)"),
    overwrite: bool = typer.Option(False, "--overwrite", help="Overwrite existing files"),
):
    """Batch convert multiple files."""
    try:
        # Expand glob patterns if any
        expanded_files = []
        for file_pattern in files:
            if '*' in str(file_pattern) or '?' in str(file_pattern):
                # Glob pattern
                parent = Path('.') if file_pattern.parent == Path('.') else file_pattern.parent
                pattern = file_pattern.name
                expanded_files.extend(parent.glob(pattern))
            else:
                expanded_files.append(file_pattern)
        
        if not expanded_files:
            Formatter.print_error("No files found matching the pattern")
            raise typer.Exit(1)
        
        # Validate batch files
        Validator.validate_batch_files(expanded_files)
        
        # Get target format
        to_format = FileFormat(to.lower())
        
        # Prepare output directory
        if output_dir:
            output_dir.mkdir(parents=True, exist_ok=True)
        
        console.print(f"\n[bold]Found {len(expanded_files)} file(s) to convert[/bold]\n")
        
        # Create batch processor
        processor = BatchProcessor()
        
        def convert_file(input_path: Path):
            """Convert a single file in batch."""
            try:
                from_format = Validator.get_file_format(input_path)
                converter = ConverterFactory.get_converter(from_format, to_format)
                
                if not converter:
                    return None, f"No converter for {from_format.value} → {to_format.value}"
                
                # Determine output path
                if output_dir:
                    output_path = output_dir / input_path.with_suffix(f".{to_format.value}").name
                else:
                    output_path = input_path.with_suffix(f".{to_format.value}")
                
                # Check if output exists
                if output_path.exists() and not overwrite:
                    return None, "Output exists (use --overwrite)"
                
                # Convert
                result = converter.convert(input_path, output_path, quality=quality)
                return result, None
                
            except Exception as e:
                return None, str(e)
        
        # Process batch with progress
        def progress_callback(current, total, filename):
            pass  # Progress is handled by ProgressTracker
        
        with ProgressTracker().track_batch(len(expanded_files), "Converting files...") as tracker:
            results = []
            for idx, file_path in enumerate(expanded_files, 1):
                tracker.update_description(f"Converting {file_path.name}... ({idx}/{len(expanded_files)})")
                output_path, error = convert_file(file_path)
                
                # Create result manually since we're not using processor's method
                from src.utils.batch_processor import BatchResult
                if error:
                    result = BatchResult(
                        input_path=file_path,
                        output_path=None,
                        status=BatchStatus.FAILED,
                        error=error,
                        size_before=file_path.stat().st_size if file_path.exists() else 0,
                        size_after=0
                    )
                else:
                    result = BatchResult(
                        input_path=file_path,
                        output_path=output_path,
                        status=BatchStatus.COMPLETED,
                        error=None,
                        size_before=file_path.stat().st_size,
                        size_after=output_path.stat().st_size if output_path else 0
                    )
                results.append(result)
                tracker.update(1)
        
        processor.results = results
        
        # Show results
        console.print()
        Formatter.print_results_table(results)
        console.print()
        
        summary = processor.get_summary()
        Formatter.print_batch_summary(summary)
        
        # Exit with error code if any failed
        if summary['failed'] > 0:
            raise typer.Exit(1)
        
    except ValidationError as e:
        Formatter.print_error(str(e))
        raise typer.Exit(1)
    except Exception as e:
        Formatter.print_error(f"Unexpected error: {str(e)}")
        raise typer.Exit(1)


@app.command()
def batch_dir(
    directory: Path = typer.Argument(..., help="Input directory"),
    from_ext: str = typer.Option(..., "--from", help="Source file extension"),
    to: str = typer.Option(..., "--to", "-t", help="Target format"),
    output_dir: Optional[Path] = typer.Option(None, "--output-dir", "-o", help="Output directory"),
    recursive: bool = typer.Option(False, "--recursive", "-r", help="Search recursively"),
    quality: int = typer.Option(95, "--quality", "-q", help="Quality for image/PDF (1-100)"),
    overwrite: bool = typer.Option(False, "--overwrite", help="Overwrite existing files"),
):
    """Convert all files of a specific type in a directory."""
    try:
        # Find files
        files = FileHandler.find_files_by_extension(directory, from_ext, recursive)
        
        if not files:
            Formatter.print_warning(f"No .{from_ext} files found in {directory}")
            raise typer.Exit(0)
        
        console.print(f"[bold]Found {len(files)} .{from_ext} file(s)[/bold]\n")
        
        # Process batch conversion
        to_format = FileFormat(to.lower())
        
        # Create batch processor
        processor = BatchProcessor()
        
        # Process files
        with ProgressTracker.batch_progress(len(files), "Converting files") as update_progress:
            result = processor.process_batch(
                files=files,
                to_format=to_format,
                output_dir=output_dir,
                quality=quality,
                overwrite=overwrite,
                progress_callback=update_progress
            )
        
        # Display results
        Formatter.print_batch_summary(result)
        
        # Exit with error code if there were failures
        if result.failed > 0:
            raise typer.Exit(1)
            
    except Exception as e:
        Formatter.print_error(f"Error: {str(e)}")
        raise typer.Exit(1)


@app.command()
def formats():
    """List all supported file formats and conversions."""
    try:
        Formatter.print_header("Supported File Formats", "File Converter CLI")
        
        # Get all supported conversions
        conversions = ConverterFactory.get_all_supported_conversions()
        
        Formatter.print_supported_formats(conversions)
        
        console.print("\n[dim]For more information, visit the documentation.[/dim]\n")
        
    except Exception as e:
        Formatter.print_error(f"Error: {str(e)}")
        raise typer.Exit(1)


@app.command()
def info(
    file: Path = typer.Argument(..., help="File to get information about")
):
    """Get detailed information about a file."""
    try:
        Validator.validate_file_exists(file)
        
        file_info = FileHandler.get_file_info(file)
        Formatter.print_file_info(file_info)
        
    except ValidationError as e:
        Formatter.print_error(str(e))
        raise typer.Exit(1)
    except Exception as e:
        Formatter.print_error(f"Error: {str(e)}")
        raise typer.Exit(1)


@app.command()
def version():
    """Show version information."""
    from src import __version__
    console.print(f"[bold cyan]File Converter CLI[/bold cyan] version [green]{__version__}[/green]")


if __name__ == "__main__":
    app()
