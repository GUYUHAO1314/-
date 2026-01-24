#!/usr/bin/env python3
"""
Example: How to use the dataset downloader

This script demonstrates how to download a prediction dataset
using the dataset downloader tool.
"""

import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from download_dataset import DatasetDownloader


def example_1_single_file():
    """Example 1: Download a single file without checksum."""
    print("=" * 60)
    print("Example 1: Download single file without checksum")
    print("=" * 60)
    
    downloader = DatasetDownloader(output_dir="my_datasets")
    
    # Replace with your actual dataset URL
    url = "https://example.com/my_prediction_data.csv"
    
    print(f"Downloading from: {url}")
    print("Note: This will skip checksum verification\n")
    
    # Uncomment to actually download:
    # filepath = downloader.download_file(url, filename="prediction_data.csv")
    # print(f"Downloaded to: {filepath}")
    
    print("(Commented out to prevent actual download in example)\n")


def example_2_single_file_with_checksum():
    """Example 2: Download a single file with checksum verification."""
    print("=" * 60)
    print("Example 2: Download single file with checksum")
    print("=" * 60)
    
    downloader = DatasetDownloader(output_dir="my_datasets", max_retries=10)
    
    url = "https://example.com/important_data.csv"
    expected_checksum = "abc123def456..."  # Replace with actual checksum
    
    print(f"Downloading from: {url}")
    print(f"Expected checksum: {expected_checksum}")
    print("This will verify file integrity after download\n")
    
    # Uncomment to actually download:
    # filepath = downloader.download_file(
    #     url=url,
    #     filename="verified_data.csv",
    #     expected_checksum=expected_checksum,
    #     checksum_algorithm="sha256"
    # )
    # print(f"Downloaded and verified: {filepath}")
    
    print("(Commented out to prevent actual download in example)\n")


def example_3_multiple_files():
    """Example 3: Download multiple files from configuration."""
    print("=" * 60)
    print("Example 3: Download multiple files from config")
    print("=" * 60)
    
    # Create a sample configuration
    config = {
        "dataset_name": "Complete Prediction Dataset",
        "description": "Training, test, and validation data",
        "files": [
            {
                "url": "https://example.com/train.csv",
                "filename": "train.csv",
                "checksum": "abc123...",
                "checksum_algorithm": "sha256",
                "description": "Training data"
            },
            {
                "url": "https://example.com/test.csv",
                "filename": "test.csv",
                "checksum": "def456...",
                "checksum_algorithm": "sha256",
                "description": "Test data"
            },
            {
                "url": "https://example.com/validation.csv",
                "filename": "validation.csv",
                "checksum": "ghi789...",
                "checksum_algorithm": "sha256",
                "description": "Validation data"
            }
        ]
    }
    
    # Save configuration to file
    config_path = "my_dataset_config.json"
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"Created configuration file: {config_path}")
    print(f"Dataset: {config['dataset_name']}")
    print(f"Files to download: {len(config['files'])}")
    
    # Download all files
    downloader = DatasetDownloader(output_dir="my_datasets")
    
    print("\nTo download this dataset, run:")
    print(f"  python3 download_dataset.py {config_path}\n")
    
    # Uncomment to actually download:
    # downloaded_files = downloader.download_dataset(config_path)
    # print("All files downloaded successfully!")
    # for name, path in downloaded_files.items():
    #     print(f"  {name}: {path}")
    
    print("(Commented out to prevent actual download in example)\n")


def example_4_calculate_checksum():
    """Example 4: Calculate checksum for your own files."""
    print("=" * 60)
    print("Example 4: Calculate checksum for existing files")
    print("=" * 60)
    
    # This is useful if you have files and want to create a config
    downloader = DatasetDownloader()
    
    # Example: Calculate checksum for a local file
    local_file = "some_file.csv"
    
    print(f"To calculate checksum for '{local_file}':")
    print("  downloader = DatasetDownloader()")
    print(f"  checksum = downloader.calculate_checksum('{local_file}', 'sha256')")
    print(f"  print(checksum)")
    
    print("\nYou can then use this checksum in your config file")
    print("to ensure downloaded files match your originals.\n")


def main():
    """Run all examples."""
    print("\n")
    print("*" * 60)
    print("*" + " " * 58 + "*")
    print("*  Dataset Downloader - Usage Examples" + " " * 20 + "*")
    print("*" + " " * 58 + "*")
    print("*" * 60)
    print("\n")
    
    examples = [
        example_1_single_file,
        example_2_single_file_with_checksum,
        example_3_multiple_files,
        example_4_calculate_checksum,
    ]
    
    for example in examples:
        example()
        input("Press Enter to continue to next example...")
        print("\n")
    
    print("=" * 60)
    print("Examples completed!")
    print("=" * 60)
    print("\nFor more information, see README.md")
    print("To use the downloader, edit the URLs and checksums above,")
    print("uncomment the download lines, and run this script.\n")


if __name__ == "__main__":
    main()
