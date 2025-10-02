# VS Code Installation Finder

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

**A powerful Python tool to find and catalog all Visual Studio Code installations on Windows systems**

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Download](#download) • [Building](#building)

</div>

---

## 📋 Overview

VS Code Installation Finder is a comprehensive utility that scans your entire Windows drive to locate all Visual Studio Code installations, including:

- ✅ Standard installations (Program Files, AppData)
- ✅ Portable versions (extracted ZIP files)
- ✅ VS Code Insiders builds
- ✅ Custom installation locations
- ✅ Multiple versions side-by-side

Perfect for system administrators, developers managing multiple VS Code versions, or anyone who wants to audit their VS Code installations.

## ✨ Features

### 🔍 Comprehensive Scanning
- **Smart Detection**: Checks common installation paths first for speed
- **Deep Scan**: Walks entire C: drive to find portable/custom installations
- **Multiple Formats**: Finds both `Code.exe` and `Code - Insiders.exe`

### 📊 Detailed Reporting
- **Version Information**: Extracts exact version from product.json
- **Installation Type**: Identifies Standard, Portable, or Insiders
- **Disk Usage**: Calculates folder size for each installation
- **Modification Dates**: Shows when each installation was last updated

### 💾 Multiple Export Formats
- **TXT**: Human-readable report for quick review
- **CSV**: Import into Excel for analysis
- **JSON**: Structured data for automation/scripting

### 🚀 User-Friendly
- **Progress Indicators**: See what's being scanned in real-time
- **Graceful Errors**: Handles permission issues automatically
- **Cross-Drive Support**: Can scan any drive (C:, D:, etc.)
- **Standalone EXE**: No Python installation required!

## 🖼️ Screenshot

```
================================================================================
  VS CODE INSTALLATION FINDER
================================================================================

🔍 Scanning C:\ for Visual Studio Code installations...

📂 Checking common installation paths...

🔎 Performing full drive scan of C:\...
  ✓ Found: C:\Users\user\Downloads\VSCode-win32-x64-1.100.2\Code.exe
  ✓ Found: C:\Users\user\Downloads\VSCode-win32-x64-1.104.2\Code.exe

================================================================================
✅ FOUND 2 VS CODE INSTALLATION(S)
================================================================================

[1] Portable - Version 1.100.2
    📁 C:\Users\user\Downloads\VSCode-win32-x64-1.100.2
    💾 Size: 423.5 MB
    📅 Modified: 2025-09-15 14:30:22

[2] Portable - Version 1.104.2
    📁 C:\Users\user\Downloads\VSCode-win32-x64-1.104.2
    💾 Size: 430.1 MB
    📅 Modified: 2025-10-01 22:45:10

📊 RESULTS EXPORTED TO:
  📄 Text Report: C:\Users\user\vscode_installations_20251002_210530.txt
  📊 CSV File:    C:\Users\user\vscode_installations_20251002_210530.csv
  📋 JSON File:   C:\Users\user\vscode_installations_20251002_210530.json

✅ Scan complete!
```

## 📥 Download

### Pre-built Executable (Recommended for End Users)

Download the latest standalone executable from the [Releases](../../releases) page:

- **VSCode_Finder.exe** (~8 MB)
- No Python installation required
- Works on any Windows system
- Single-click to run

### From Source (For Developers)

```bash
git clone https://github.com/yourusername/vscode-finder.git
cd vscode-finder
pip install -r requirements.txt
python vscode_finder.py
```

## 🚀 Usage

### Using the Executable

#### Method 1: Double-Click
1. Download `VSCode_Finder.exe`
2. Double-click to run
3. Wait for scan to complete
4. Check your user folder for results

#### Method 2: Command Line
```cmd
VSCode_Finder.exe
```

#### Method 3: As Administrator (Recommended)
- Right-click `VSCode_Finder.exe`
- Select "Run as administrator"
- Ensures access to all folders

### Using Python Script

#### Basic Usage
```bash
python vscode_finder.py
```

#### Scan Different Drive
Edit `vscode_finder.py` line 176:
```python
installations = find_vscode_installations('D:\\')  # Change C:\ to D:\
```

#### Import as Module
```python
from vscode_finder import find_vscode_installations, export_results

# Find installations
installations = find_vscode_installations('C:\\')

# Export results
txt_file, csv_file, json_file = export_results(installations)
```

## 📦 Installation

### For End Users

**Option 1: Download Executable**
1. Go to [Releases](../../releases)
2. Download `VSCode_Finder.exe`
3. Run it - that's it!

### For Developers

**Requirements:**
- Python 3.8 or higher
- Windows OS

**Install from source:**
```bash
# Clone the repository
git clone https://github.com/yourusername/vscode-finder.git
cd vscode-finder

# Install dependencies (optional, for detailed version info)
pip install -r requirements.txt

# Run the script
python vscode_finder.py
```

## 🔨 Building

### Build Your Own Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --name "VSCode_Finder" --clean vscode_finder.py

# Executable will be in dist/VSCode_Finder.exe
```

### Build Options

**Standard build (console window):**
```bash
pyinstaller --onefile vscode_finder.py
```

**With custom icon:**
```bash
pyinstaller --onefile --icon=icon.ico vscode_finder.py
```

**Optimized (smaller size):**
```bash
pyinstaller --onefile --strip vscode_finder.py
```

## 📋 Requirements

### Runtime Requirements
- **OS**: Windows 7 or higher (tested on Windows 10/11)
- **Python**: 3.8+ (only if running from source)
- **Disk Space**: ~8 MB for executable

### Optional Dependencies
```
pywin32>=305  # For detailed Windows file version info
```

Without `pywin32`, the script uses `product.json` which works perfectly fine.

## 📄 Output Format

### Text Report (.txt)
```
[1] Portable Installation
--------------------------------------------------------------------------------
Executable:  C:\Users\user\Downloads\VSCode-win32-x64-1.104.2\Code.exe
Folder:      C:\Users\user\Downloads\VSCode-win32-x64-1.104.2
Version:     1.104.2
Size:        430.1 MB
Modified:    2025-10-01 22:45:10
```

### CSV Format (.csv)
| type | path | folder | version | size_mb | modified |
|------|------|--------|---------|---------|----------|
| Portable | C:\...\Code.exe | C:\...\VSCode-win32-x64-1.104.2 | 1.104.2 | 430.1 | 2025-10-01 22:45:10 |

### JSON Format (.json)
```json
{
  "scan_date": "2025-10-02T21:05:30.123456",
  "total_found": 2,
  "installations": [
    {
      "path": "C:\\Users\\user\\Downloads\\VSCode-win32-x64-1.104.2\\Code.exe",
      "folder": "C:\\Users\\user\\Downloads\\VSCode-win32-x64-1.104.2",
      "version": "1.104.2",
      "type": "Portable",
      "size_mb": 430.1,
      "modified": "2025-10-01 22:45:10"
    }
  ]
}
```

## ⚙️ Configuration

The script automatically scans C:\ by default. To customize:

### Scan Multiple Drives
```python
def main():
    for drive in ['C:\\', 'D:\\', 'E:\\']:
        installations = find_vscode_installations(drive)
        # ... process results
```

### Change Output Location
```python
# In export_results function, change:
save_dir = Path.home()  # Default: user home directory
# To:
save_dir = Path('C:\\VSCode_Reports')  # Custom location
```

### Skip System Folders
Already configured to skip:
- `windows`
- `$recycle.bin`
- `system volume information`
- `$windows.~bt`
- `perflogs`
- `recovery`

Add more in the `find_vscode_installations` function.

## 🐛 Troubleshooting

### "Windows protected your PC" Warning
**Solution**: Click "More info" → "Run anyway"  
**Reason**: Unsigned executable (normal for free tools)

### Scan Too Slow
**Solutions**:
- Run as Administrator (faster file access)
- Close other disk-intensive programs
- Use an SSD instead of HDD
- The script shows progress - be patient!

### Permission Denied Errors
**Solution**: Run as Administrator  
**Note**: Some errors are normal for system folders and can be ignored

### No Installations Found
**Possible Reasons**:
- VS Code not installed on C: drive
- Installed on different drive (D:, E:)
- Non-standard installation name

**Solution**: Modify the script to scan other drives

### Version Shows "Unknown"
**Solution**: Install `pywin32` package  
```bash
pip install pywin32
```

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Ideas for Contributions
- [ ] Add support for macOS/Linux
- [ ] GUI interface
- [ ] Support for other Electron apps (Atom, etc.)
- [ ] Installation comparison/diff tool
- [ ] Automatic cleanup of old versions
- [ ] Registry integration check

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python 3.13.3
- Packaged with PyInstaller 6.16.0
- Inspired by the need to manage multiple VS Code installations

## 📞 Support

- **Issues**: [GitHub Issues](../../issues)
- **Discussions**: [GitHub Discussions](../../discussions)
- **Email**: your.email@example.com (optional)

## 🗺️ Roadmap

- [x] Basic scanning functionality
- [x] Multiple export formats
- [x] Standalone executable
- [ ] GUI version
- [ ] macOS/Linux support
- [ ] VS Code extensions scanner
- [ ] Settings backup/restore
- [ ] Automatic version cleanup

## 📊 Stats

- **Script Size**: ~12 KB (Python source)
- **Executable Size**: ~8 MB (standalone)
- **Scan Speed**: ~5-15 minutes (typical C: drive)
- **Memory Usage**: <50 MB
- **Python Version**: 3.8+

## ⭐ Star History

If this tool helped you, please consider giving it a star! ⭐

---

<div align="center">

**Made with ❤️ for the VS Code community**

[Report Bug](../../issues) • [Request Feature](../../issues) • [Give Feedback](../../discussions)

</div>
