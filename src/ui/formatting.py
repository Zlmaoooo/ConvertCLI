"""
Terminal formatting utilities using Rich.
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns
from rich import box
from typing import List, Dict, Optional
from pathlib import Path


console = Console()


class Formatter:
    """Handles terminal output formatting."""
    
    @staticmethod
    def print_header(title: str, subtitle: Optional[str] = None) -> None:
        """
        Print a formatted header.
        
        Args:
            title: Main title
            subtitle: Optional subtitle
        """
        text = Text(title, style="bold cyan", justify="center")
        if subtitle:
            text.append(f"\n{subtitle}", style="dim")
        
        panel = Panel(
            text,
            box=box.DOUBLE,
            border_style="cyan",
            padding=(1, 2)
        )
        console.print(panel)
    
    @staticmethod
    def print_success(message: str) -> None:
        """
        Print a success message.
        
        Args:
            message: Success message
        """
        console.print(f"[bold green]✓[/bold green] {message}")
    
    @staticmethod
    def print_error(message: str) -> None:
        """
        Print an error message.
        
        Args:
            message: Error message
        """
        console.print(f"[bold red]✗[/bold red] {message}")
    
    @staticmethod
    def print_warning(message: str) -> None:
        """
        Print a warning message.
        
        Args:
            message: Warning message
        """
        console.print(f"[bold yellow]⚠[/bold yellow] {message}")
    
    @staticmethod
    def print_info(message: str) -> None:
        """
        Print an info message.
        
        Args:
            message: Info message
        """
        console.print(f"[bold blue]ℹ[/bold blue] {message}")
    
    @staticmethod
    def print_conversion_info(from_format: str, to_format: str, filename: str) -> None:
        """
        Print conversion information.
        
        Args:
            from_format: Source format
            to_format: Target format
            filename: File name
        """
        console.print(
            f"[dim]Converting[/dim] [cyan]{filename}[/cyan] "
            f"[dim]from[/dim] [yellow]{from_format.upper()}[/yellow] "
            f"[dim]→[/dim] [green]{to_format.upper()}[/green]"
        )
    
    @staticmethod
    def print_file_info(file_info: Dict) -> None:
        """
        Print detailed file information.
        
        Args:
            file_info: Dictionary with file information
        """
        table = Table(title="File Information", box=box.ROUNDED, show_header=False)
        table.add_column("Property", style="cyan", width=20)
        table.add_column("Value", style="white")
        
        table.add_row("Name", file_info.get('name', 'N/A'))
        table.add_row("Path", file_info.get('path', 'N/A'))
        table.add_row("Size", file_info.get('size_formatted', 'N/A'))
        table.add_row("Format", f".{file_info.get('extension', 'N/A')}")
        table.add_row("Modified", file_info.get('modified', 'N/A'))
        
        console.print(table)
    
    @staticmethod
    def print_batch_summary(summary: Dict) -> None:
        """
        Print batch processing summary.
        
        Args:
            summary: Dictionary with summary statistics
        """
        table = Table(title="Batch Conversion Summary", box=box.DOUBLE, border_style="cyan")
        table.add_column("Metric", style="cyan", width=25)
        table.add_column("Value", style="white", justify="right")
        
        table.add_row("Total Files", str(summary['total']))
        
        completed_style = "bold green" if summary['completed'] > 0 else "dim"
        table.add_row("Completed", f"[{completed_style}]{summary['completed']}[/{completed_style}]")
        
        failed_style = "bold red" if summary['failed'] > 0 else "dim"
        table.add_row("Failed", f"[{failed_style}]{summary['failed']}[/{failed_style}]")
        
        success_rate = summary['success_rate']
        rate_style = "green" if success_rate >= 80 else "yellow" if success_rate >= 50 else "red"
        table.add_row("Success Rate", f"[{rate_style}]{success_rate:.1f}%[/{rate_style}]")
        
        console.print(table)
    
    @staticmethod
    def print_supported_formats(formats_by_type: Dict[str, List]) -> None:
        """
        Print supported file formats.
        
        Args:
            formats_by_type: Dictionary mapping converter types to format lists
        """
        console.print("\n[bold cyan]Supported Conversions:[/bold cyan]\n")
        
        for conv_type, conversions in formats_by_type.items():
            panel_content = []
            for from_fmt, to_fmt in conversions:
                panel_content.append(
                    f"[yellow]{from_fmt.value.upper()}[/yellow] → [green]{to_fmt.value.upper()}[/green]"
                )
            
            if panel_content:
                panel = Panel(
                    "\n".join(panel_content),
                    title=f"[bold]{conv_type.capitalize()}[/bold]",
                    border_style="cyan",
                    box=box.ROUNDED
                )
                console.print(panel)
    
    @staticmethod
    def print_results_table(results: List) -> None:
        """
        Print batch processing results in a table.
        
        Args:
            results: List of BatchResult objects
        """
        table = Table(title="Conversion Results", box=box.ROUNDED)
        table.add_column("File", style="cyan", no_wrap=False)
        table.add_column("Status", justify="center", width=12)
        table.add_column("Size Before", justify="right", width=12)
        table.add_column("Size After", justify="right", width=12)
        table.add_column("Error", style="red dim", no_wrap=False)
        
        for result in results:
            status_icon = "✓" if result.status.value == "completed" else "✗"
            status_color = "green" if result.status.value == "completed" else "red"
            status_text = f"[{status_color}]{status_icon} {result.status.value}[/{status_color}]"
            
            size_before = Formatter._format_bytes(result.size_before)
            size_after = Formatter._format_bytes(result.size_after) if result.size_after > 0 else "-"
            
            error_text = result.error[:50] + "..." if result.error and len(result.error) > 50 else (result.error or "")
            
            table.add_row(
                result.input_path.name,
                status_text,
                size_before,
                size_after,
                error_text
            )
        
        console.print(table)
    
    @staticmethod
    def _format_bytes(size: int) -> str:
        """Format bytes to human-readable string."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
    
    @staticmethod
    def print_divider() -> None:
        """Print a visual divider."""
        console.print("─" * console.width, style="dim")
    
    @staticmethod
    def clear_screen() -> None:
        """Clear the terminal screen."""
        console.clear()
    
    @staticmethod
    def print_welcome() -> None:
        """Print welcome screen."""
        Formatter.clear_screen()
        welcome_text = Text()
        welcome_text.append("🔄 File Converter CLI\n", style="bold cyan")
        welcome_text.append("Free & Open-Source File Conversion Tool", style="dim")
        
        panel = Panel(
            welcome_text,
            box=box.DOUBLE,
            border_style="cyan",
            padding=(1, 2)
        )
        console.print(panel)
        console.print()
