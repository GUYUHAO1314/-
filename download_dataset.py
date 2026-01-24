#!/usr/bin/env python3
"""
Dataset Download Tool with Complete Data Verification
=======================================================
This script downloads prediction datasets with robust error handling,
retry logic, and validation to ensure no missing parts.

Features:
- Automatic retry on failure
- Resume interrupted downloads
- Checksum verification
- Progress tracking
- Multi-part download support
- Comprehensive logging
"""

import os
import sys
import hashlib
import requests
import time
import argparse
import json
from pathlib import Path
from typing import Optional, Dict, List
from tqdm import tqdm


class DatasetDownloader:
    """Downloads datasets with complete integrity verification."""
    
    def __init__(self, output_dir: str = "datasets", max_retries: int = 5, 
                 chunk_size: int = 8192, verify_ssl: bool = True):
        """
        Initialize the dataset downloader.
        
        Args:
            output_dir: Directory to save downloaded datasets
            max_retries: Maximum number of retry attempts
            chunk_size: Size of chunks for streaming download (bytes)
            verify_ssl: Whether to verify SSL certificates
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.max_retries = max_retries
        self.chunk_size = chunk_size
        self.verify_ssl = verify_ssl
        self.session = requests.Session()
        
    def calculate_checksum(self, filepath: Path, algorithm: str = "sha256") -> str:
        """
        Calculate checksum of a file.
        
        Args:
            filepath: Path to the file
            algorithm: Hash algorithm (md5, sha1, sha256, etc.)
            
        Returns:
            Hexadecimal checksum string
        """
        hash_func = hashlib.new(algorithm)
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(self.chunk_size), b''):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    
    def download_file(self, url: str, filename: Optional[str] = None,
                     expected_checksum: Optional[str] = None,
                     checksum_algorithm: str = "sha256") -> Path:
        """
        Download a file with retry logic and verification.
        
        Args:
            url: URL to download from
            filename: Output filename (default: extract from URL)
            expected_checksum: Expected checksum for verification
            checksum_algorithm: Hash algorithm for checksum
            
        Returns:
            Path to downloaded file
            
        Raises:
            Exception: If download fails after all retries or checksum mismatch
        """
        if filename is None:
            filename = url.split('/')[-1]
            if not filename:
                filename = "dataset.dat"
        
        filepath = self.output_dir / filename
        temp_filepath = self.output_dir / f"{filename}.tmp"
        
        print(f"Downloading: {url}")
        print(f"Destination: {filepath}")
        
        for attempt in range(1, self.max_retries + 1):
            try:
                # Check if file exists
                if filepath.exists():
                    if expected_checksum:
                        print(f"File already exists, verifying checksum...")
                        actual_checksum = self.calculate_checksum(filepath, checksum_algorithm)
                        if actual_checksum == expected_checksum:
                            print(f"✓ File already downloaded and verified")
                            return filepath
                        else:
                            print(f"✗ Existing file checksum mismatch, re-downloading...")
                            filepath.unlink()
                    else:
                        # No checksum provided, assume file is complete if it exists
                        print(f"✓ File already exists (no checksum verification)")
                        return filepath
                
                # Start fresh download or resume
                headers = {}
                mode = 'wb'
                initial_size = 0
                
                if temp_filepath.exists():
                    initial_size = temp_filepath.stat().st_size
                    headers['Range'] = f'bytes={initial_size}-'
                    mode = 'ab'
                    print(f"Resuming from byte {initial_size}")
                
                response = self.session.get(url, stream=True, headers=headers,
                                           verify=self.verify_ssl, timeout=30)
                response.raise_for_status()
                
                # Get total size
                try:
                    total_size = int(response.headers.get('content-length', 0))
                except (ValueError, TypeError):
                    total_size = 0
                
                if 'content-range' in response.headers:
                    try:
                        total_size = int(response.headers['content-range'].split('/')[-1])
                    except (ValueError, TypeError, IndexError):
                        pass  # Keep the previous total_size value
                
                # Download with progress bar
                progress_bar = tqdm(
                    total=total_size,
                    initial=initial_size,
                    unit='B',
                    unit_scale=True,
                    desc=filename
                )
                
                with open(temp_filepath, mode) as f:
                    for chunk in response.iter_content(chunk_size=self.chunk_size):
                        if chunk:
                            f.write(chunk)
                            progress_bar.update(len(chunk))
                
                progress_bar.close()
                
                # Move temp file to final location
                if filepath.exists():
                    filepath.unlink()
                temp_filepath.rename(filepath)
                
                # Verify checksum if provided
                if expected_checksum:
                    print(f"Verifying checksum...")
                    actual_checksum = self.calculate_checksum(filepath, checksum_algorithm)
                    if actual_checksum != expected_checksum:
                        raise ValueError(
                            f"Checksum mismatch!\n"
                            f"Expected: {expected_checksum}\n"
                            f"Actual: {actual_checksum}"
                        )
                    print(f"✓ Checksum verified: {actual_checksum}")
                
                # Verify file size
                file_size = filepath.stat().st_size
                if total_size > 0 and file_size != total_size:
                    raise ValueError(
                        f"File size mismatch! Expected {total_size} bytes, "
                        f"got {file_size} bytes"
                    )
                
                print(f"✓ Download complete: {filepath}")
                return filepath
                
            except Exception as e:
                print(f"Attempt {attempt}/{self.max_retries} failed: {str(e)}")
                if attempt < self.max_retries:
                    wait_time = min(2 ** attempt, 60)  # Exponential backoff, max 60s
                    print(f"Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    print(f"✗ Failed to download after {self.max_retries} attempts")
                    if temp_filepath.exists():
                        temp_filepath.unlink()
                    raise
    
    def download_dataset(self, config_path: str) -> Dict[str, Path]:
        """
        Download a complete dataset from a configuration file.
        
        Args:
            config_path: Path to JSON configuration file
            
        Returns:
            Dictionary mapping file names to downloaded paths
            
        Configuration file format:
        {
            "dataset_name": "My Dataset",
            "files": [
                {
                    "url": "http://example.com/file1.csv",
                    "filename": "train.csv",
                    "checksum": "abc123...",
                    "checksum_algorithm": "sha256"
                },
                ...
            ]
        }
        """
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        print(f"\nDownloading dataset: {config.get('dataset_name', 'Unknown')}")
        print(f"Total files: {len(config['files'])}")
        print("-" * 60)
        
        downloaded_files = {}
        failed_files = []
        
        for i, file_info in enumerate(config['files'], 1):
            print(f"\n[{i}/{len(config['files'])}] Processing file...")
            try:
                # Filter out empty checksum strings
                checksum = file_info.get('checksum') or None
                filepath = self.download_file(
                    url=file_info['url'],
                    filename=file_info.get('filename'),
                    expected_checksum=checksum,
                    checksum_algorithm=file_info.get('checksum_algorithm', 'sha256')
                )
                downloaded_files[file_info.get('filename', filepath.name)] = filepath
            except Exception as e:
                print(f"✗ Failed to download {file_info['url']}: {str(e)}")
                failed_files.append(file_info['url'])
        
        print("\n" + "=" * 60)
        print(f"Download Summary:")
        print(f"  Successful: {len(downloaded_files)}/{len(config['files'])}")
        print(f"  Failed: {len(failed_files)}/{len(config['files'])}")
        
        if failed_files:
            print(f"\nFailed files:")
            for url in failed_files:
                print(f"  - {url}")
            raise Exception(
                f"Dataset download incomplete! {len(failed_files)} file(s) failed. "
                f"Please check the errors above and retry."
            )
        
        print("\n✓ All dataset files downloaded successfully!")
        print(f"Dataset location: {self.output_dir.absolute()}")
        return downloaded_files


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Download prediction datasets with complete verification",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download from a configuration file
  python download_dataset.py config.json
  
  # Download single file with checksum
  python download_dataset.py --url https://example.com/data.csv \\
                            --checksum abc123... --algorithm sha256
  
  # Specify output directory
  python download_dataset.py config.json --output ./my_datasets
        """
    )
    
    parser.add_argument('config', nargs='?',
                       help='Path to dataset configuration JSON file')
    parser.add_argument('--url', help='Single file URL to download')
    parser.add_argument('--filename', help='Output filename for single file download')
    parser.add_argument('--checksum', help='Expected checksum for verification')
    parser.add_argument('--algorithm', default='sha256',
                       help='Checksum algorithm (default: sha256)')
    parser.add_argument('--output', '-o', default='datasets',
                       help='Output directory (default: datasets)')
    parser.add_argument('--retries', type=int, default=5,
                       help='Maximum retry attempts (default: 5)')
    parser.add_argument('--no-verify-ssl', action='store_true',
                       help='Disable SSL certificate verification')
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.config and not args.url:
        parser.error("Either config file or --url must be provided")
    
    downloader = DatasetDownloader(
        output_dir=args.output,
        max_retries=args.retries,
        verify_ssl=not args.no_verify_ssl
    )
    
    try:
        if args.config:
            # Download from config file
            downloader.download_dataset(args.config)
        else:
            # Download single file
            downloader.download_file(
                url=args.url,
                filename=args.filename,
                expected_checksum=args.checksum,
                checksum_algorithm=args.algorithm
            )
        
        return 0
    except Exception as e:
        print(f"\n✗ Error: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
