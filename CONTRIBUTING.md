# Contributing to Speech-to-Text & Translation App

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on what is best for the community
- Show empathy towards other community members

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- Clear, descriptive title
- Detailed steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable
- Environment details (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. Include:

- Clear description of the enhancement
- Use case and benefits
- Possible implementation approach
- Any relevant examples

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/your-feature`)
3. **Make your changes**
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed
4. **Run tests** (`pytest`)
5. **Commit your changes** (`git commit -m 'Add some feature'`)
6. **Push to the branch** (`git push origin feature/your-feature`)
7. **Open a Pull Request**

### Code Style

#### Python (Backend)
- Follow PEP 8
- Use Black for formatting: `black backend/`
- Use type hints where appropriate
- Add docstrings to functions and classes

#### JavaScript (Frontend)
- Follow ESLint configuration
- Use meaningful variable names
- Add comments for complex logic

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Maintain or improve code coverage

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=backend --cov-report=html
```

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests

Example:
```
Add real-time transcription feature

- Implement WebSocket connection
- Add streaming audio processing
- Update frontend UI for live display

Closes #123
```

## Development Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- FFmpeg

### Setup Steps

1. Clone your fork
```bash
git clone https://github.com/your-username/Speech-to-Text-Translation-App.git
cd Speech-to-Text-Translation-App
```

2. Install backend dependencies
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If available
```

3. Install frontend dependencies
```bash
cd frontend
npm install
```

4. Run tests
```bash
pytest
cd frontend && npm test
```

## Project Structure

```
Speech-to-Text-Translation-App/
├── backend/           # Python FastAPI backend
├── frontend/          # Vue.js frontend
├── tests/            # Test suite
└── docs/             # Documentation
```

## Questions?

Feel free to open an issue for questions or reach out to the maintainers.

Thank you for contributing! 🎉
