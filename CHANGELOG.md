# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-10-02

### Added
- Initial release of VS Code Installation Finder
- Full C: drive scanning for VS Code installations
- Detection of Standard, Portable, and Insiders installations
- Version extraction from product.json
- Multiple export formats: TXT, CSV, JSON
- Folder size calculation for each installation
- Smart scanning with common paths checked first
- Progress indicators during scan
- Graceful error handling for permission issues
- Standalone executable build support with PyInstaller
- Comprehensive documentation and usage guide

### Features
- Detects `Code.exe` and `Code - Insiders.exe`
- Skips system folders for faster scanning
- Shows real-time progress during scan
- Exports timestamped result files
- Cross-drive support (configurable)
- Module import support for scripting

### Documentation
- Detailed README with usage examples
- Installation instructions
- Building guide for executable
- Troubleshooting section
- Contributing guidelines
- MIT License

## [Unreleased]

### Planned Features
- GUI interface
- macOS and Linux support
- VS Code extensions scanner
- Settings backup/restore functionality
- Automatic cleanup of old versions
- Multi-drive scanning from GUI
- Installation comparison tool
- Registry integration check

---

**Note**: This is the initial release. Future versions will be documented here.
