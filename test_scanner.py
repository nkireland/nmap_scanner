#!/usr/bin/env python3
"""
Test script for the Nmap Scanner Application
This script demonstrates the basic functionality without requiring user input.

⚠️  NOTE: Some nmap scan types (particularly SYN scans and OS detection) may require 
    sudo/administrator privileges to run properly. If you encounter permission errors,
    try running this script with sudo: sudo python3 test_scanner.py
"""

import subprocess
import sys
import os
from nmap_scanner import NmapScanner


def test_scanner_functionality():
    """Test the scanner functionality with a simple localhost scan."""
    print("🧪 Testing Nmap Scanner Application")
    print("="*50)
    
    scanner = NmapScanner()
    
    # Test target validation
    print("\n1. Testing target validation...")
    test_targets = [
        "127.0.0.1",
        "localhost", 
        "192.168.1.0/24",
        "invalid.target",
        "256.256.256.256"
    ]
    
    for target in test_targets:
        is_valid = scanner.validate_target(target)
        status = "✅" if is_valid else "❌"
        print(f"   {status} {target}: {is_valid}")
    
    # Test filename generation
    print("\n2. Testing filename generation...")
    filename = scanner.generate_output_filename("127.0.0.1", "1")
    print(f"   Generated filename: {filename}")
    
    # Test a quick localhost scan (if user confirms)
    print("\n3. Testing actual scan functionality...")
    print("   This will run a quick scan on localhost (127.0.0.1)")
    response = input("   Run test scan? (y/n): ").strip().lower()
    
    if response in ['y', 'yes']:
        print("   Running quick scan on localhost...")
        success, stdout, stderr = scanner.run_scan("127.0.0.1", "1")
        
        if success:
            print("   ✅ Test scan completed successfully!")
            print("   📄 Scan output preview:")
            print("   " + "-"*40)
            # Show first few lines of output
            lines = stdout.split('\n')[:10]
            for line in lines:
                print(f"   {line}")
            if len(stdout.split('\n')) > 10:
                print("   ... (truncated)")
        else:
            print("   ❌ Test scan failed!")
            print(f"   Error: {stderr}")
    else:
        print("   Skipping test scan.")
    
    print("\n✅ Test completed!")


if __name__ == "__main__":
    test_scanner_functionality()
