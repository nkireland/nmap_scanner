#!/usr/bin/env python3
"""
Example usage of the Nmap Scanner Application
This script shows how to use the scanner programmatically.
"""

from nmap_scanner import NmapScanner


def example_usage():
    """Demonstrate programmatic usage of the scanner."""
    print("📚 Nmap Scanner - Example Usage")
    print("="*40)
    
    # Create scanner instance
    scanner = NmapScanner()
    
    # Example 1: Quick scan of localhost
    print("\n🔍 Example 1: Quick scan of localhost")
    print("-" * 40)
    
    target = "127.0.0.1"
    scan_type = "1"  # Quick Scan
    
    print(f"Target: {target}")
    print(f"Scan Type: {scanner.scan_types[scan_type]['name']}")
    
    success, stdout, stderr = scanner.run_scan(target, scan_type)
    
    if success:
        print("✅ Scan completed successfully!")
        # Save to file
        filename = scanner.generate_output_filename(target, scan_type)
        scanner.save_to_file(stdout, filename)
        print(f"📁 Results saved to: {filename}")
        
        # Show summary
        lines = stdout.split('\n')
        for line in lines:
            if 'open' in line.lower() or 'closed' in line.lower():
                print(f"   {line}")
    else:
        print(f"❌ Scan failed: {stderr}")
    
    # Example 2: Custom scan
    print("\n🔍 Example 2: Custom scan")
    print("-" * 40)
    
    # Simulate custom scan by directly calling nmap
    custom_command = "-sS -p 22,80,443,8080"
    target = "localhost"
    
    print(f"Target: {target}")
    print(f"Custom Command: {custom_command}")
    
    nmap_command = f"nmap {custom_command} {target}"
    print(f"Full Command: {nmap_command}")
    
    # Note: In a real scenario, you would use scanner.run_scan() with scan_type "10"
    # and provide the custom command through the interactive interface
    
    print("\n✅ Examples completed!")
    print("\nTo run the full interactive application:")
    print("   python3 nmap_scanner.py")


if __name__ == "__main__":
    example_usage()
