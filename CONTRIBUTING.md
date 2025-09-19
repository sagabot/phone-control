# Contributing to Phone Control

Thank you for your interest in contributing to Phone Control! We welcome contributions from the community.

## 🤝 How to Contribute

### Reporting Issues
- Use the [GitHub Issues](https://github.com/yourusername/phone-control/issues) page
- Search existing issues before creating a new one
- Provide detailed information about the problem
- Include steps to reproduce the issue

### Suggesting Features
- Use the [GitHub Discussions](https://github.com/yourusername/phone-control/discussions) page
- Describe the feature and its benefits
- Consider if it fits the project's scope

### Code Contributions

#### 1. Fork the Repository
```bash
git clone https://github.com/yourusername/phone-control.git
cd phone-control
```

#### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

#### 3. Make Your Changes
- Follow the existing code style
- Add comments for complex logic
- Test your changes thoroughly

#### 4. Test Your Changes
```bash
# Test Python server
python simple_server.py

# Test Android app
# Open in Android Studio and run tests
```

#### 5. Commit Your Changes
```bash
git add .
git commit -m "Add: brief description of your changes"
```

#### 6. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```

## 📋 Development Guidelines

### Code Style
- **Kotlin**: Follow Android Kotlin style guide
- **Python**: Follow PEP 8 style guide
- **Comments**: Write clear, concise comments
- **Naming**: Use descriptive variable and function names

### Testing
- Test on multiple Android versions (7.0+)
- Test on different operating systems (Windows, macOS, Linux)
- Test network connectivity scenarios
- Test edge cases and error conditions

### Documentation
- Update README.md for new features
- Add inline code comments
- Update API documentation if applicable

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment**:
   - Android version
   - Phone model
   - Python version
   - Operating system

2. **Steps to Reproduce**:
   - Clear, numbered steps
   - Expected vs actual behavior

3. **Logs**:
   - Android logs (if applicable)
   - Python server logs
   - Error messages

4. **Screenshots**:
   - If UI-related issue

## ✨ Feature Requests

When suggesting features:

1. **Problem**: What problem does this solve?
2. **Solution**: How should it work?
3. **Alternatives**: What other approaches were considered?
4. **Additional Context**: Any other relevant information

## 🏗️ Project Structure

```
phone-control/
├── app/                          # Android app
│   ├── src/main/java/           # Kotlin source code
│   ├── src/main/res/            # Resources (layouts, strings, etc.)
│   └── build.gradle             # Android dependencies
├── simple_server.py             # Python HTTP server
├── laptop_server.py             # Python WebSocket server (legacy)
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── LICENSE                      # MIT License
└── CONTRIBUTING.md              # This file
```

## 🔧 Development Setup

### Android Development
1. Install Android Studio
2. Open the project
3. Sync Gradle files
4. Run on device or emulator

### Python Development
1. Install Python 3.7+
2. Install dependencies: `pip install -r requirements.txt`
3. Run server: `python simple_server.py`

## 📝 Pull Request Process

1. **Fork** the repository
2. **Create** a feature branch
3. **Make** your changes
4. **Test** thoroughly
5. **Update** documentation
6. **Submit** pull request

### Pull Request Template
- **Description**: What does this PR do?
- **Type**: Bug fix, feature, documentation, etc.
- **Testing**: How was this tested?
- **Screenshots**: If UI changes
- **Checklist**: Ensure all items are completed

## 🎯 Areas for Contribution

- **UI/UX Improvements**: Better user interface design
- **Performance**: Optimize network communication
- **Features**: New functionality
- **Documentation**: Improve guides and examples
- **Testing**: Add more test cases
- **Bug Fixes**: Fix reported issues

## 📞 Getting Help

- **GitHub Issues**: For bug reports and feature requests
- **GitHub Discussions**: For questions and general discussion
- **Email**: your.email@example.com

## 🙏 Recognition

Contributors will be:
- Listed in the README.md
- Mentioned in release notes
- Given credit in commit history

Thank you for contributing to Phone Control! 🎉
