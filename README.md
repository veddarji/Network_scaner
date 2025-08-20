# Network Scanner with Flask UI

A modern web-based network scanner that allows you to discover devices on your network using ARP scanning with a beautiful, responsive web interface.

## Features

- 🕸️ **ARP-based Network Scanning**: Uses Scapy for efficient network device discovery
- 🌐 **Modern Web UI**: Beautiful, responsive interface built with Bootstrap 5
- ⚡ **Real-time Results**: Live scanning with progress indicators
- 📊 **Detailed Device Information**: IP addresses, MAC addresses, and hostnames
- 🔒 **Error Handling**: Comprehensive error handling and validation
- 📱 **Mobile Responsive**: Works perfectly on desktop and mobile devices

## Prerequisites

- Python 3.7 or higher
- Administrator/root privileges (required for network scanning)
- Network access

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the web interface**:
   Open your browser and navigate to `http://localhost:5000`

## Usage

1. **Enter Network Address**: 
   - Use CIDR notation (e.g., `192.168.1.0/24`)
   - Common examples:
     - `192.168.1.0/24` (Class C network)
     - `10.0.0.0/24` (Private network)
     - `172.16.0.0/16` (Private network)

2. **Start Scan**: Click the "Start Scan" button

3. **View Results**: 
   - Results will appear in a table format
   - Shows IP address, MAC address, hostname, and status
   - Summary shows total devices found and scan timestamp

## Important Notes

⚠️ **Administrator Privileges Required**: Network scanning requires elevated privileges on most systems.

**Windows**: Run PowerShell or Command Prompt as Administrator
**Linux/Mac**: Use `sudo python app.py`

## Security Considerations

- This tool is for legitimate network administration purposes only
- Only scan networks you own or have permission to scan
- Be aware of your organization's network policies
- Some networks may block or flag ARP scanning

## Troubleshooting

### Common Issues:

1. **Permission Denied**:
   - Run as administrator/root
   - Ensure you have network interface access

2. **No Devices Found**:
   - Check if the network address is correct
   - Verify network connectivity
   - Some devices may not respond to ARP requests

3. **Import Errors**:
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

## File Structure

```
Network_scaner/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # Web interface template
├── requirements.txt      # Python dependencies
├── README.md            # This file

```

## API Endpoints

- `GET /` - Main web interface
- `POST /scan` - Start network scan
- `GET /health` - Health check endpoint

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is for educational and legitimate network administration purposes only.
