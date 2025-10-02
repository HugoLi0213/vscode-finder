# Contributing to VS Code Installation Finder

Thank you for considering contributing to VS Code Installation Finder! 🎉

## How to Contribute

### Reporting Bugs 🐛

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your Windows version and Python version
- Any error messages or screenshots

### Suggesting Features 💡

Feature requests are welcome! Please:
- Check if the feature already exists or is planned
- Describe the feature and its use case
- Explain why it would be useful
- Consider if it fits the project scope

### Pull Requests 🔧

1. **Fork** the repository
2. **Create** a new branch (`git checkout -b feature/AmazingFeature`)
3. **Make** your changes
4. **Test** thoroughly on Windows
5. **Commit** with clear messages (`git commit -m 'Add AmazingFeature'`)
6. **Push** to your branch (`git push origin feature/AmazingFeature`)
7. **Open** a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions
- Comment complex logic
- Keep functions focused and modular

### Testing

Before submitting:
- Test on Windows 10/11
- Test with different VS Code installations (Standard, Portable, Insiders)
- Ensure the script handles errors gracefully
- Verify all export formats (TXT, CSV, JSON) work correctly

### Areas for Contribution

- **Cross-platform support**: macOS and Linux versions
- **GUI interface**: Tkinter or PyQt based GUI
- **Performance improvements**: Faster scanning algorithms
- **Additional features**: Extensions scanner, settings backup, etc.
- **Documentation**: Improve README, add examples, create wiki
- **Testing**: Unit tests, integration tests
- **Localization**: Translations to other languages

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/vscode-finder.git
cd vscode-finder

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the script
python vscode_finder.py
```

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on what is best for the community
- Show empathy towards others

## Questions?

Feel free to open an issue for any questions or discussions!

Thank you for contributing! 🙏
