#!/usr/bin/env python3
"""
Test script for the Markov Text Generator

This script runs various tests to ensure the generator works correctly.
"""

import subprocess
import sys
from pathlib import Path


def run_command(cmd):
    """Run a command and return the output."""
    try:
        result = subprocess.run(
            cmd, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=30
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)


def test_basic_functionality():
    """Test basic functionality with a simple corpus."""
    print("🧪 Testing basic functionality...")
    
    test_text = "Hello world. Hello there. World is beautiful."
    cmd = f'python markov_text_generator.py --text "{test_text}" --length 10 --seed 42'
    
    success, stdout, stderr = run_command(cmd)
    
    if success and "Sample" in stdout:
        print("✅ Basic functionality test passed")
        return True
    else:
        print(f"❌ Basic functionality test failed")
        print(f"Error: {stderr}")
        return False


def test_file_input():
    """Test file input functionality."""
    print("🧪 Testing file input...")
    
    if not Path("sample_corpus.txt").exists():
        print("⚠️  sample_corpus.txt not found, skipping file test")
        return True
    
    cmd = 'python markov_text_generator.py --file sample_corpus.txt --length 20 --seed 123'
    
    success, stdout, stderr = run_command(cmd)
    
    if success and "Sample" in stdout:
        print("✅ File input test passed")
        return True
    else:
        print(f"❌ File input test failed")
        print(f"Error: {stderr}")
        return False


def test_different_orders():
    """Test different Markov chain orders."""
    print("🧪 Testing different orders...")
    
    test_text = "The cat sat on the mat. The dog ran in the park. The cat and dog played together."
    
    for order in [1, 2]:
        cmd = f'python markov_text_generator.py --text "{test_text}" --length 15 --order {order} --seed 42'
        success, stdout, stderr = run_command(cmd)
        
        if success and "Sample" in stdout:
            print(f"✅ Order {order} test passed")
        else:
            print(f"❌ Order {order} test failed")
            print(f"Error: {stderr}")
            return False
    
    return True


def test_reproducibility():
    """Test that the same seed produces the same output."""
    print("🧪 Testing reproducibility...")
    
    test_text = "Simple test text for reproducibility check."
    
    # Run with same seed twice
    cmd = f'python markov_text_generator.py --text "{test_text}" --length 10 --seed 999'
    
    success1, stdout1, stderr1 = run_command(cmd)
    success2, stdout2, stderr2 = run_command(cmd)
    
    if success1 and success2 and stdout1 == stdout2:
        print("✅ Reproducibility test passed")
        return True
    else:
        print("❌ Reproducibility test failed")
        print(f"First run: {stdout1}")
        print(f"Second run: {stdout2}")
        return False


def test_help():
    """Test that help is displayed correctly."""
    print("🧪 Testing help display...")
    
    cmd = 'python markov_text_generator.py --help'
    success, stdout, stderr = run_command(cmd)
    
    if success and "usage:" in stdout.lower():
        print("✅ Help test passed")
        return True
    else:
        print("❌ Help test failed")
        return False


def main():
    """Run all tests."""
    print("🚀 Starting Markov Text Generator Tests\n")
    
    tests = [
        test_help,
        test_basic_functionality,
        test_file_input,
        test_different_orders,
        test_reproducibility,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
        print()
    
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The Markov generator is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the implementation.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
