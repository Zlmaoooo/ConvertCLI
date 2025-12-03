"""
File handling utilities for file operations.
"""

from pathlib import Path
from typing import List, Optional
import shutil
from datetime import datetime


class FileHandler:
    """Handles file system operations."""
    
    @staticmethod
    def ensure_directory(path: Path) -> None:
        """
        Ensure a directory exists, create if it doesn't.
        
        Args:
            path: Path to directory
        """
        path.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def get_safe_filename(filename: str) -> str:
        """
        Get a safe filename by removing/replacing invalid characters.
        
        Args:
            filename: Original filename
            
        Returns:
            Safe filename
        """
        # Replace invalid characters
        invalid_chars = '<>:"/\\|?*'
        safe_name = filename
        for char in invalid_chars:
            safe_name = safe_name.replace(char, '_')
        
        return safe_name
    
    @staticmethod
    def get_unique_filename(path: Path) -> Path:
        """
        Get a unique filename by appending a number if file exists.
        
        Args:
            path: Desired file path
            
        Returns:
            Unique file path
        """
        if not path.exists():
            return path
        
        # Split filename and extension
        stem = path.stem
        suffix = path.suffix
        parent = path.parent
        
        # Try appending numbers
        counter = 1
        while True:
            new_path = parent / f"{stem}_{counter}{suffix}"
            if not new_path.exists():
                return new_path
            counter += 1
    
    @staticmethod
    def get_file_size(path: Path) -> int:
        """
        Get file size in bytes.
        
        Args:
            path: Path to file
            
        Returns:
            File size in bytes
        """
        return path.stat().st_size
    
    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """
        Format file size in human-readable format.
        
        Args:
            size_bytes: Size in bytes
            
        Returns:
            Formatted size string (e.g., "1.5 MB")
        """
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} PB"
    
    @staticmethod
    def get_file_info(path: Path) -> dict:
        """
        Get comprehensive file information.
        
        Args:
            path: Path to file
            
        Returns:
            Dictionary with file information
        """
        stat = path.stat()
        return {
            'name': path.name,
            'path': str(path.absolute()),
            'size': stat.st_size,
            'size_formatted': FileHandler.format_file_size(stat.st_size),
            'extension': path.suffix.lower().lstrip('.'),
            'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
            'created': datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
        }
    
    @staticmethod
    def copy_file(source: Path, destination: Path, overwrite: bool = False) -> Path:
        """
        Copy a file to a destination.
        
        Args:
            source: Source file path
            destination: Destination file path
            overwrite: Whether to overwrite if destination exists
            
        Returns:
            Path to copied file
            
        Raises:
            FileExistsError: If destination exists and overwrite is False
        """
        if destination.exists() and not overwrite:
            raise FileExistsError(f"Destination already exists: {destination}")
        
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        return destination
    
    @staticmethod
    def move_file(source: Path, destination: Path, overwrite: bool = False) -> Path:
        """
        Move a file to a destination.
        
        Args:
            source: Source file path
            destination: Destination file path
            overwrite: Whether to overwrite if destination exists
            
        Returns:
            Path to moved file
            
        Raises:
            FileExistsError: If destination exists and overwrite is False
        """
        if destination.exists() and not overwrite:
            raise FileExistsError(f"Destination already exists: {destination}")
        
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(destination))
        return destination
    
    @staticmethod
    def delete_file(path: Path, safe: bool = True) -> bool:
        """
        Delete a file.
        
        Args:
            path: Path to file
            safe: If True, don't raise error if file doesn't exist
            
        Returns:
            True if file was deleted, False if it didn't exist
            
        Raises:
            FileNotFoundError: If file doesn't exist and safe is False
        """
        if not path.exists():
            if safe:
                return False
            raise FileNotFoundError(f"File not found: {path}")
        
        path.unlink()
        return True
    
    @staticmethod
    def find_files(
        directory: Path,
        pattern: str = "*",
        recursive: bool = False
    ) -> List[Path]:
        """
        Find files matching a pattern in a directory.
        
        Args:
            directory: Directory to search
            pattern: Glob pattern to match
            recursive: Whether to search recursively
            
        Returns:
            List of matching file paths
        """
        if recursive:
            return list(directory.rglob(pattern))
        else:
            return list(directory.glob(pattern))
    
    @staticmethod
    def find_files_by_extension(
        directory: Path,
        extension: str,
        recursive: bool = False
    ) -> List[Path]:
        """
        Find files by extension in a directory.
        
        Args:
            directory: Directory to search
            extension: File extension (with or without dot)
            recursive: Whether to search recursively
            
        Returns:
            List of matching file paths
        """
        # Ensure extension starts with dot
        if not extension.startswith('.'):
            extension = f'.{extension}'
        
        pattern = f"*{extension}"
        return FileHandler.find_files(directory, pattern, recursive)
    
    @staticmethod
    def create_backup(path: Path, backup_dir: Optional[Path] = None) -> Path:
        """
        Create a backup of a file.
        
        Args:
            path: Path to file to backup
            backup_dir: Optional backup directory (default: same directory)
            
        Returns:
            Path to backup file
        """
        if backup_dir:
            backup_dir.mkdir(parents=True, exist_ok=True)
            backup_path = backup_dir / f"{path.stem}_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}{path.suffix}"
        else:
            backup_path = path.with_name(f"{path.stem}_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}{path.suffix}")
        
        shutil.copy2(path, backup_path)
        return backup_path
