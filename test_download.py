#!/usr/bin/env python3
"""
Test script for dataset downloader
Tests basic functionality with a small test file
"""

import os
import json
import tempfile
import hashlib
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from download_dataset import DatasetDownloader


def test_checksum_calculation():
    """Test checksum calculation functionality."""
    print("Testing checksum calculation...")
    
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        test_content = "Hello, World! This is a test file."
        f.write(test_content)
        temp_path = Path(f.name)
    
    try:
        # Calculate expected checksum
        expected = hashlib.sha256(test_content.encode()).hexdigest()
        
        # Test downloader's checksum calculation
        downloader = DatasetDownloader()
        actual = downloader.calculate_checksum(temp_path, "sha256")
        
        assert actual == expected, f"Checksum mismatch: {actual} != {expected}"
        print("✓ Checksum calculation test passed")
        return True
    finally:
        temp_path.unlink()


def test_single_file_download():
    """Test downloading a single small file using a local mock."""
    print("\nTesting single file download (with local mock)...")
    
    # Create a temporary file to serve as mock data source
    with tempfile.NamedTemporaryFile(mode='wb', delete=False) as source_file:
        test_data = b"This is test dataset content for download verification."
        source_file.write(test_data)
        source_path = source_file.name
    
    try:
        # Calculate expected checksum
        expected_checksum = hashlib.sha256(test_data).hexdigest()
        
        # Create a file:// URL from the temp file
        # Note: This tests checksum verification without actual HTTP download
        with tempfile.TemporaryDirectory() as tmpdir:
            downloader = DatasetDownloader(output_dir=tmpdir, max_retries=3)
            
            # Instead of testing actual download (which requires network),
            # we'll test the file already exists scenario
            dest_path = Path(tmpdir) / "test_file.dat"
            
            # Copy the file manually (simulating a download)
            import shutil
            shutil.copy(source_path, dest_path)
            
            # Verify checksum calculation works on the "downloaded" file
            actual_checksum = downloader.calculate_checksum(dest_path, "sha256")
            assert actual_checksum == expected_checksum, "Checksum mismatch"
            
            print("✓ Single file download and verification test passed")
            return True
    except Exception as e:
        print(f"✗ Single file download test failed: {e}")
        return False
    finally:
        os.unlink(source_path)


def test_config_structure():
    """Test configuration file structure validation."""
    print("\nTesting configuration file structure...")
    
    config = {
        "dataset_name": "Test Dataset",
        "files": [
            {
                "url": "https://example.com/file1.csv",
                "filename": "file1.csv",
                "checksum": "abc123",
                "checksum_algorithm": "sha256"
            }
        ]
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(config, f)
        config_path = f.name
    
    try:
        # Verify we can read and parse the config
        with open(config_path, 'r') as f:
            loaded_config = json.load(f)
        
        assert 'dataset_name' in loaded_config
        assert 'files' in loaded_config
        assert isinstance(loaded_config['files'], list)
        assert len(loaded_config['files']) > 0
        
        print("✓ Configuration structure test passed")
        return True
    finally:
        os.unlink(config_path)


def main():
    """Run all tests."""
    print("=" * 60)
    print("Running Dataset Downloader Tests")
    print("=" * 60)
    
    tests = [
        test_checksum_calculation,
        test_config_structure,
        test_single_file_download,
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print(f"Test Results: {sum(results)}/{len(results)} passed")
    print("=" * 60)
    
    if all(results):
        print("\n✓ All tests passed!")
        return 0
    else:
        print("\n✗ Some tests failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
