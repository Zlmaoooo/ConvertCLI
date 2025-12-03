"""
Progress indicators for file conversions.
"""

from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
    TaskProgressColumn,
    TimeRemainingColumn,
    TimeElapsedColumn
)
from rich.console import Console
from contextlib import contextmanager
from typing import Optional


console = Console()


class ProgressTracker:
    """Manages progress tracking for conversions."""
    
    def __init__(self):
        """Initialize progress tracker."""
        self.progress: Optional[Progress] = None
    
    @contextmanager
    def track_single_file(self, description: str = "Converting..."):
        """
        Context manager for tracking single file conversion with a spinner.
        
        Args:
            description: Description to show
        """
        with Progress(
            SpinnerColumn(),
            TextColumn("[bold blue]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task(description, total=None)
            try:
                yield progress
            finally:
                progress.update(task, completed=True)
    
    @contextmanager
    def track_batch(self, total: int, description: str = "Converting files..."):
        """
        Context manager for tracking batch conversion with progress bar.
        
        Args:
            total: Total number of items
            description: Description to show
        """
        with Progress(
            SpinnerColumn(),
            TextColumn("[bold blue]{task.description}"),
            BarColumn(bar_width=40),
            TaskProgressColumn(),
            TimeElapsedColumn(),
            TimeRemainingColumn(),
            console=console
        ) as progress:
            task = progress.add_task(description, total=total)
            self.progress = progress
            self.task_id = task
            try:
                yield self
            finally:
                self.progress = None
    
    def update(self, advance: int = 1, description: Optional[str] = None):
        """
        Update progress.
        
        Args:
            advance: Number of steps to advance
            description: Optional new description
        """
        if self.progress:
            if description:
                self.progress.update(self.task_id, advance=advance, description=description)
            else:
                self.progress.update(self.task_id, advance=advance)
    
    def update_description(self, description: str):
        """
        Update progress description.
        
        Args:
            description: New description
        """
        if self.progress:
            self.progress.update(self.task_id, description=description)
    
    @staticmethod
    def show_spinner(message: str = "Processing..."):
        """
        Show a simple spinner.
        
        Args:
            message: Message to display
        """
        with console.status(f"[bold blue]{message}"):
            pass


def create_batch_progress() -> Progress:
    """
    Create a progress bar for batch operations.
    
    Returns:
        Progress instance
    """
    return Progress(
        SpinnerColumn(),
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=40),
        TaskProgressColumn(),
        TextColumn("•"),
        TimeElapsedColumn(),
        TextColumn("•"),
        TimeRemainingColumn(),
        console=console
    )


def create_download_progress() -> Progress:
    """
    Create a progress bar for downloads or file operations.
    
    Returns:
        Progress instance
    """
    return Progress(
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=50),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console
    )


def create_simple_progress() -> Progress:
    """
    Create a simple progress indicator.
    
    Returns:
        Progress instance
    """
    return Progress(
        SpinnerColumn(),
        TextColumn("[bold blue]{task.description}"),
        console=console
    )
