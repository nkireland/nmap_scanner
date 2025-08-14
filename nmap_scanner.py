#!/usr/bin/env python3
"""
Nmap Scanner Application
A Python application that provides an interactive interface for running various nmap scans.
"""

import subprocess
import sys
import os
import datetime
import ipaddress
import re
from typing import Optional, List, Tuple


class NmapScanner:
    def __init__(self):
        self.scan_types = {
            "1": {
                "name": "Quick Scan (Top 1000 ports)",
                "command": "-sS -T4 --top-ports 1000",
                "description": "Fast scan of the most common 1000 ports using SYN scan"
            },
            "2": {
                "name": "Full Port Scan",
                "command": "-sS -T4 -p-",
                "description": "Scan all 65535 ports using SYN scan"
            },
            "3": {
                "name": "Service Detection",
                "command": "-sS -sV -T4 --top-ports 1000",
                "description": "Quick scan with service and version detection"
            },
            "4": {
                "name": "Full Service Detection",
                "command": "-sS -sV -T4 -p-",
                "description": "Full port scan with service and version detection"
            },
            "5": {
                "name": "OS Detection",
                "command": "-sS -O -T4 --top-ports 1000",
                "description": "Quick scan with OS detection"
            },
            "6": {
                "name": "Aggressive Scan",
                "command": "-sS -sV -O -A -T4 --top-ports 1000",
                "description": "Aggressive scan with all detection methods"
            },
            "7": {
                "name": "UDP Scan",
                "command": "-sU -T4 --top-ports 100",
                "description": "UDP scan of top 100 ports"
            },
            "8": {
                "name": "Script Scan",
                "command": "-sS -sC -T4 --top-ports 1000",
                "description": "Quick scan with default script scan"
            },
            "9": {
                "name": "Vulnerability Scan",
                "command": "-sS -sV -sC -T4 --script vuln --top-ports 1000",
                "description": "Scan with vulnerability detection scripts"
            },
            "10": {
                "name": "Custom Scan",
                "command": "",
                "description": "Enter your own nmap command"
            }
        }

    def validate_target(self, target: str) -> bool:
        """Validate if the target is a valid IP address, hostname, or CIDR."""
        try:
            # Check if it's a valid IP address or CIDR
            ipaddress.ip_network(target, strict=False)
            return True
        except ValueError:
            # Check if it's a valid hostname (basic validation)
            hostname_pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$'
            if re.match(hostname_pattern, target):
                return True
            return False

    def get_target_input(self) -> str:
        """Get and validate target input from user."""
        while True:
            target = input("\nEnter target (IP address, hostname, or CIDR): ").strip()
            if not target:
                print("❌ Target cannot be empty. Please try again.")
                continue
            
            if self.validate_target(target):
                return target
            else:
                print("❌ Invalid target format. Please enter a valid IP address, hostname, or CIDR.")

    def display_scan_types(self):
        """Display available scan types."""
        print("\n" + "="*60)
        print("🔍 AVAILABLE NMAP SCAN TYPES")
        print("="*60)
        
        for key, scan_info in self.scan_types.items():
            print(f"{key:>2}. {scan_info['name']}")
            print(f"    {scan_info['description']}")
            print()

    def get_scan_choice(self) -> str:
        """Get user's scan type choice."""
        while True:
            choice = input("Select scan type (1-10): ").strip()
            if choice in self.scan_types:
                return choice
            else:
                print("❌ Invalid choice. Please select a number between 1-10.")

    def get_custom_command(self) -> str:
        """Get custom nmap command from user."""
        print("\nEnter your custom nmap command (without 'nmap' prefix):")
        print("Example: -sS -sV -p 80,443,22,21")
        custom_cmd = input("Command: ").strip()
        return custom_cmd

    def generate_output_filename(self, target: str, scan_type: str) -> str:
        """Generate a filename for the scan output."""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        # Clean target for filename
        clean_target = re.sub(r'[^\w\-\.]', '_', target)
        scan_name = self.scan_types[scan_type]["name"].replace(" ", "_").replace("(", "").replace(")", "")
        return f"nmap_scan_{clean_target}_{scan_name}_{timestamp}.txt"

    def run_scan(self, target: str, scan_type: str) -> Tuple[bool, str, str]:
        """Run the nmap scan and return results."""
        scan_info = self.scan_types[scan_type]
        
        if scan_type == "10":  # Custom scan
            custom_cmd = self.get_custom_command()
            if not custom_cmd:
                return False, "", "Custom command cannot be empty."
            nmap_command = f"nmap {custom_cmd} {target}"
        else:
            nmap_command = f"nmap {scan_info['command']} {target}"

        print(f"\n🚀 Running: {nmap_command}")
        print("⏳ Please wait...\n")

        try:
            # Run the nmap command
            result = subprocess.run(
                nmap_command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=3600  # 1 hour timeout
            )
            
            if result.returncode == 0:
                return True, result.stdout, result.stderr
            else:
                return False, result.stdout, result.stderr
                
        except subprocess.TimeoutExpired:
            return False, "", "Scan timed out after 1 hour."
        except FileNotFoundError:
            return False, "", "nmap command not found. Please ensure nmap is installed and in your PATH."
        except Exception as e:
            return False, "", f"Error running scan: {str(e)}"

    def save_to_file(self, content: str, filename: str) -> bool:
        """Save scan results to a file."""
        try:
            with open(filename, 'w') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"❌ Error saving to file: {str(e)}")
            return False

    def display_results(self, success: bool, stdout: str, stderr: str, filename: str):
        """Display scan results."""
        print("\n" + "="*60)
        print("📊 SCAN RESULTS")
        print("="*60)
        
        if success:
            print("✅ Scan completed successfully!")
            print(f"📁 Results saved to: {filename}")
            print("\n" + "-"*60)
            print("SCAN OUTPUT:")
            print("-"*60)
            print(stdout)
            
            if stderr:
                print("\n" + "-"*60)
                print("WARNINGS/ERRORS:")
                print("-"*60)
                print(stderr)
        else:
            print("❌ Scan failed!")
            if stdout:
                print("\nSTDOUT:")
                print(stdout)
            if stderr:
                print("\nSTDERR:")
                print(stderr)

    def run(self):
        """Main application loop."""
        print("🔍 NMAP SCANNER APPLICATION")
        print("="*40)
        print("Interactive nmap scanning tool")
        print("="*40)

        while True:
            try:
                # Get target
                target = self.get_target_input()
                
                # Display scan types
                self.display_scan_types()
                
                # Get scan choice
                scan_choice = self.get_scan_choice()
                
                # Run scan
                success, stdout, stderr = self.run_scan(target, scan_choice)
                
                # Generate output filename
                filename = self.generate_output_filename(target, scan_choice)
                
                # Save results to file
                if success and stdout:
                    self.save_to_file(stdout, filename)
                
                # Display results
                self.display_results(success, stdout, stderr, filename)
                
                # Ask if user wants to run another scan
                print("\n" + "="*60)
                another = input("Run another scan? (y/n): ").strip().lower()
                if another not in ['y', 'yes']:
                    print("👋 Goodbye!")
                    break
                    
            except KeyboardInterrupt:
                print("\n\n⚠️  Scan interrupted by user.")
                break
            except Exception as e:
                print(f"\n❌ Unexpected error: {str(e)}")
                continue


def main():
    """Main entry point."""
    scanner = NmapScanner()
    scanner.run()


if __name__ == "__main__":
    main()
