"""
Batch processing utilities for converting multiple files.
"""

from pathlib import Path
from typing import List, Dict, Callable, Optional, Tuple
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from enum import Enum


class BatchStatus(str, Enum):
    """Status of batch processing."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class BatchResult:
    """Result of a single file conversion in batch."""
    input_path: Path
    output_path: Optional[Path]
    status: BatchStatus
    error: Optional[str] = None
    size_before: int = 0
    size_after: int = 0


class BatchProcessor:
    """Handles batch processing of multiple file conversions."""
    
    def __init__(self, max_workers: int = 4):
        """
        Initialize batch processor.
        
        Args:
            max_workers: Maximum number of parallel workers
        """
        self.max_workers = max_workers
        self.results: List[BatchResult] = []
    
    def process_batch(
        self,
        files: List[Path],
        converter_func: Callable[[Path], Tuple[Path, Optional[str]]],
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> List[BatchResult]:
        """
        Process a batch of files with the given converter function.
        
        Args:
            files: List of input file paths
            converter_func: Function that converts a file and returns (output_path, error)
            progress_callback: Optional callback for progress updates (current, total, filename)
            
        Returns:
            List of BatchResult objects
        """
        self.results = []
        total = len(files)
        
        # Process files (single-threaded for now to maintain order and simplicity)
        for idx, file_path in enumerate(files, start=1):
            if progress_callback:
                progress_callback(idx, total, file_path.name)
            
            try:
                size_before = file_path.stat().st_size
                output_path, error = converter_func(file_path)
                
                if error:
                    result = BatchResult(
                        input_path=file_path,
                        output_path=None,
                        status=BatchStatus.FAILED,
                        error=error,
                        size_before=size_before,
                        size_after=0
                    )
                else:
                    size_after = output_path.stat().st_size if output_path else 0
                    result = BatchResult(
                        input_path=file_path,
                        output_path=output_path,
                        status=BatchStatus.COMPLETED,
                        error=None,
                        size_before=size_before,
                        size_after=size_after
                    )
                
            except Exception as e:
                result = BatchResult(
                    input_path=file_path,
                    output_path=None,
                    status=BatchStatus.FAILED,
                    error=str(e),
                    size_before=0,
                    size_after=0
                )
            
            self.results.append(result)
        
        return self.results
    
    def process_batch_parallel(
        self,
        files: List[Path],
        converter_func: Callable[[Path], Tuple[Path, Optional[str]]],
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> List[BatchResult]:
        """
        Process a batch of files in parallel.
        
        Args:
            files: List of input file paths
            converter_func: Function that converts a file and returns (output_path, error)
            progress_callback: Optional callback for progress updates
            
        Returns:
            List of BatchResult objects
        """
        self.results = []
        total = len(files)
        completed = 0
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            future_to_file = {
                executor.submit(self._process_single_file, file_path, converter_func): file_path
                for file_path in files
            }
            
            # Process completed tasks
            for future in as_completed(future_to_file):
                file_path = future_to_file[future]
                completed += 1
                
                if progress_callback:
                    progress_callback(completed, total, file_path.name)
                
                try:
                    result = future.result()
                    self.results.append(result)
                except Exception as e:
                    result = BatchResult(
                        input_path=file_path,
                        output_path=None,
                        status=BatchStatus.FAILED,
                        error=str(e),
                        size_before=0,
                        size_after=0
                    )
                    self.results.append(result)
        
        return self.results
    
    def _process_single_file(
        self,
        file_path: Path,
        converter_func: Callable[[Path], Tuple[Path, Optional[str]]]
    ) -> BatchResult:
        """
        Process a single file.
        
        Args:
            file_path: Path to input file
            converter_func: Converter function
            
        Returns:
            BatchResult object
        """
        try:
            size_before = file_path.stat().st_size
            output_path, error = converter_func(file_path)
            
            if error:
                return BatchResult(
                    input_path=file_path,
                    output_path=None,
                    status=BatchStatus.FAILED,
                    error=error,
                    size_before=size_before,
                    size_after=0
                )
            else:
                size_after = output_path.stat().st_size if output_path else 0
                return BatchResult(
                    input_path=file_path,
                    output_path=output_path,
                    status=BatchStatus.COMPLETED,
                    error=None,
                    size_before=size_before,
                    size_after=size_after
                )
                
        except Exception as e:
            return BatchResult(
                input_path=file_path,
                output_path=None,
                status=BatchStatus.FAILED,
                error=str(e),
                size_before=0,
                size_after=0
            )
    
    def get_summary(self) -> Dict[str, any]:
        """
        Get summary statistics of batch processing.
        
        Returns:
            Dictionary with summary statistics
        """
        if not self.results:
            return {
                'total': 0,
                'completed': 0,
                'failed': 0,
                'success_rate': 0.0,
                'total_size_before': 0,
                'total_size_after': 0,
            }
        
        completed = sum(1 for r in self.results if r.status == BatchStatus.COMPLETED)
        failed = sum(1 for r in self.results if r.status == BatchStatus.FAILED)
        total_size_before = sum(r.size_before for r in self.results)
        total_size_after = sum(r.size_after for r in self.results if r.status == BatchStatus.COMPLETED)
        
        return {
            'total': len(self.results),
            'completed': completed,
            'failed': failed,
            'success_rate': (completed / len(self.results) * 100) if self.results else 0.0,
            'total_size_before': total_size_before,
            'total_size_after': total_size_after,
            'size_reduction': ((total_size_before - total_size_after) / total_size_before * 100) 
                            if total_size_before > 0 else 0.0,
        }
    
    def get_failed_files(self) -> List[BatchResult]:
        """
        Get list of failed conversions.
        
        Returns:
            List of BatchResult objects for failed conversions
        """
        return [r for r in self.results if r.status == BatchStatus.FAILED]
    
    def get_completed_files(self) -> List[BatchResult]:
        """
        Get list of completed conversions.
        
        Returns:
            List of BatchResult objects for completed conversions
        """
        return [r for r in self.results if r.status == BatchStatus.COMPLETED]
