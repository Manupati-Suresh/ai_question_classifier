# Contributing to AI Question Classifier

Thank you for your interest in contributing to the AI Question Classifier! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues
- Use the GitHub issue tracker to report bugs
- Include detailed information about the problem
- Provide steps to reproduce the issue
- Include your environment details (OS, Python version, etc.)

### Suggesting Features
- Open an issue with the "enhancement" label
- Describe the feature and its benefits
- Provide examples of how it would be used

### Code Contributions
1. Fork the repository
2. Create a new branch for your feature
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 🛠 Development Setup

### Prerequisites
- Python 3.7 or higher
- Git

### Setup Instructions
```bash
# Clone your fork
git clone https://github.com/yourusername/question-classifier.git
cd question-classifier

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8 mypy

# Run tests
python test_streamlit_app.py
python test_classifier.py
```

## 📝 Code Style

### Python Code Style
- Follow PEP 8 guidelines
- Use Black for code formatting: `black .`
- Use flake8 for linting: `flake8 .`
- Use type hints where appropriate
- Add docstrings for all functions and classes

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb in present tense
- Keep the first line under 50 characters
- Add detailed description if needed

Example:
```
Add batch processing feature

- Implement batch question processing
- Add CSV export functionality
- Include progress tracking
- Update documentation
```

## 🧪 Testing

### Running Tests
```bash
# Run all tests
python test_streamlit_app.py
python test_classifier.py

# Run with pytest (if installed)
pytest

# Run performance tests
python -c "from test_streamlit_app import run_performance_test; run_performance_test()"
```

### Writing Tests
- Add tests for all new features
- Ensure good test coverage
- Use descriptive test names
- Include both positive and negative test cases

## 📚 Documentation

### Code Documentation
- Add docstrings to all functions and classes
- Use clear, descriptive variable names
- Comment complex logic
- Update README.md for new features

### User Documentation
- Update STREAMLIT_GUIDE.md for UI changes
- Add examples for new features
- Update setup instructions if needed

## 🔧 Project Structure

```
question-classifier/
├── streamlit_app.py          # Main Streamlit web app
├── enhanced_classifier.py    # Enhanced classifier with AI
├── question_classifier.py    # Basic rule-based classifier
├── api_example.py           # REST API server
├── test_*.py               # Test files
├── examples/               # Usage examples
├── docs/                  # Documentation
├── .streamlit/            # Streamlit configuration
├── requirements.txt       # Python dependencies
└── README.md             # Project overview
```

## 🎯 Areas for Contribution

### High Priority
- [ ] Add more AI providers (Anthropic, Cohere, etc.)
- [ ] Improve classification accuracy
- [ ] Add more question types
- [ ] Enhance batch processing performance
- [ ] Add more visualization options

### Medium Priority
- [ ] Add user authentication
- [ ] Implement question history persistence
- [ ] Add API rate limiting
- [ ] Create mobile app version
- [ ] Add multilingual support

### Low Priority
- [ ] Add dark mode theme
- [ ] Create browser extension
- [ ] Add voice input support
- [ ] Implement A/B testing framework

## 🚀 Release Process

### Version Numbering
We use Semantic Versioning (SemVer):
- MAJOR.MINOR.PATCH
- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes (backward compatible)

### Release Steps
1. Update version in `setup.py`
2. Update CHANGELOG.md
3. Create release branch
4. Run all tests
5. Create GitHub release
6. Deploy to production

## 📋 Pull Request Checklist

Before submitting a pull request, ensure:

- [ ] Code follows the style guidelines
- [ ] All tests pass
- [ ] New features have tests
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] No merge conflicts
- [ ] PR description explains the changes

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- GitHub contributors page

## 📞 Getting Help

If you need help:
- Check existing issues and discussions
- Ask questions in GitHub Discussions
- Contact maintainers via email
- Join our community chat (if available)

## 📄 Code of Conduct

Please note that this project is released with a Contributor Code of Conduct. By participating in this project you agree to abide by its terms.

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow
- Maintain a positive environment

Thank you for contributing to AI Question Classifier! 🎉