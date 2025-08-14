# Nmap Scanner Application

A Python-based interactive nmap scanning tool that provides a user-friendly interface for running various types of network scans.

## Features

- **Interactive Menu**: Easy-to-use command-line interface
- **Multiple Scan Types**: 10 pre-configured scan types plus custom options
- **Target Validation**: Supports IP addresses, hostnames, and CIDR notation
- **Output Management**: Automatically saves results to timestamped files
- **Error Handling**: Comprehensive error handling and user feedback
- **Cross-Platform**: Works on macOS, Linux, and Windows

## Prerequisites

### Python
- Python 3.6 or higher
- No additional Python packages required (uses only standard library)

### Nmap
The application requires nmap to be installed on your system:

**macOS:**
```bash
brew install nmap
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install nmap
```

**CentOS/RHEL:**
```bash
sudo yum install nmap
```

**Windows:**
Download and install from [https://nmap.org/download.html](https://nmap.org/download.html)

## Installation

1. Clone or download the application files
2. Navigate to the application directory
3. Make the script executable (optional):
   ```bash
   chmod +x nmap_scanner.py
   ```

## Usage

### Running the Application

```bash
python3 nmap_scanner.py
```

### Available Scan Types

1. **Quick Scan (Top 1000 ports)** - Fast scan of the most common 1000 ports using SYN scan
2. **Full Port Scan** - Scan all 65535 ports using SYN scan
3. **Service Detection** - Quick scan with service and version detection
4. **Full Service Detection** - Full port scan with service and version detection
5. **OS Detection** - Quick scan with OS detection
6. **Aggressive Scan** - Aggressive scan with all detection methods
7. **UDP Scan** - UDP scan of top 100 ports
8. **Script Scan** - Quick scan with default script scan
9. **Vulnerability Scan** - Scan with vulnerability detection scripts
10. **Custom Scan** - Enter your own nmap command

### Example Usage

```
🔍 NMAP SCANNER APPLICATION
========================================
Interactive nmap scanning tool
========================================

Enter target (IP address, hostname, or CIDR): 192.168.1.1

============================================================
🔍 AVAILABLE NMAP SCAN TYPES
============================================================

 1. Quick Scan (Top 1000 ports)
    Fast scan of the most common 1000 ports using SYN scan

 2. Full Port Scan
    Scan all 65535 ports using SYN scan

 3. Service Detection
    Quick scan with service and version detection

...

Select scan type (1-10): 1

🚀 Running: nmap -sS -T4 --top-ports 1000 192.168.1.1
⏳ Please wait...

============================================================
📊 SCAN RESULTS
============================================================
✅ Scan completed successfully!
📁 Results saved to: nmap_scan_192.168.1.1_Quick_Scan_Top_1000_ports_20231201_143022.txt

------------------------------------------------------------
SCAN OUTPUT:
------------------------------------------------------------
Starting Nmap 7.94 ( https://nmap.org ) at 2023-12-01 14:30 EST
Nmap scan report for 192.168.1.1
Host is up (0.0010s latency).
Not shown: 999 closed ports
PORT   STATE SERVICE
80/tcp open  http

Nmap done: 1 IP address (1 host up) scanned in 1.23 seconds
```

## Output Files

Scan results are automatically saved to text files with the following naming convention:
```
nmap_scan_{target}_{scan_type}_{timestamp}.txt
```

Example: `nmap_scan_192.168.1.1_Quick_Scan_Top_1000_ports_20231201_143022.txt`

## Security Considerations

⚠️ **Important Security Notes:**

1. **Legal Compliance**: Only scan networks and systems you own or have explicit permission to scan
2. **Network Impact**: Some scans can be resource-intensive and may impact network performance
3. **Detection**: Aggressive scans may be detected by intrusion detection systems
4. **Firewall Rules**: Ensure your firewall allows the necessary traffic for scanning

## Troubleshooting

### Common Issues

**"nmap command not found"**
- Ensure nmap is installed and in your system PATH
- Try running `nmap --version` in terminal to verify installation

**Permission Denied Errors**
- Some scan types require root/administrator privileges
- On Unix-like systems, you may need to run with `sudo`

**Scan Timeouts**
- Large networks or slow targets may cause timeouts
- The application has a 1-hour timeout limit per scan

**Invalid Target Errors**
- Ensure the target format is correct (IP, hostname, or CIDR)
- Check for typos in the target specification

## License

This application is provided as-is for educational and authorized security testing purposes.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## Disclaimer

This tool is intended for legitimate security testing and network administration purposes only. Users are responsible for ensuring they have proper authorization before scanning any network or system.
