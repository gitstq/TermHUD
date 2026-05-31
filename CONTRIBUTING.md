# Contributing to TermHUD 🦐

Thank you for your interest in contributing to TermHUD! This guide outlines the process for contributing to the project.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- `pip` package manager

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or: venv\Scripts\activate  # Windows

# Install in development mode with test dependencies
pip install -e ".[dev]"
```

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage report
pytest --cov=termhud --cov-report=term-missing

# Run a specific test file
pytest tests/test_engine.py
```

## 📝 Contribution Workflow

### 1. Fork & Branch
```bash
git checkout -b feat/your-feature-name
```

### 2. Make Changes
- Follow the existing code style (PEP 8)
- Add docstrings to new functions and classes
- Add tests for new functionality
- Keep changes focused and minimal

### 3. Commit Messages
Follow the [Angular Commit Convention](https://www.conventionalcommits.org/):

```
feat: add new theme support
fix: correct progress bar rendering for 0%
docs: update README installation guide
refactor: simplify HUDState parsing logic
test: add edge case tests for JSON reader
style: format code with black
chore: update dependencies
```

### 4. Submit PR
- Push to your fork
- Open a Pull Request against the `main` branch
- Describe your changes clearly
- Reference any related issues

## 🏗️ Project Structure

```
TermHUD/
├── src/termhud/          # Source code
│   ├── __init__.py       # Package init & version
│   ├── cli.py            # Command-line interface
│   ├── engine.py         # Core rendering engine
│   ├── config.py         # Configuration management
│   ├── reader.py         # JSON stream reader
│   └── presets/          # Built-in presets
│       └── __init__.py
├── tests/                # Test suite
├── examples/             # Example JSON files
├── pyproject.toml       # Project configuration
└── README.md             # Documentation
```

## 🎨 Adding New Themes

1. Add your theme to the `THEMES` dictionary in `src/termhud/engine.py`
2. Include all required color keys: `bg`, `fg`, `accent`, `warning`, `danger`, `success`, `info`, `muted`, `border`
3. Add tests for the new theme in `tests/test_engine.py`

## 📋 Adding New Presets

1. Create a new preset dictionary in `src/termhud/presets/__init__.py`
2. Register it in the `ALL_PRESETS` dictionary
3. Add tests in `tests/test_presets.py`

## 🐛 Reporting Bugs

1. Open an issue on GitHub
2. Include: OS, Python version, TermHUD version
3. Provide steps to reproduce
4. Include expected vs actual behavior
5. Paste any error messages

## 💡 Feature Requests

1. Open an issue with the `[Feature]` tag
2. Describe the use case and expected behavior
3. Provide example JSON input/output if applicable

## 📄 Code of Conduct

- Be respectful and constructive
- Focus on the technical merits of ideas
- Help maintain a welcoming community

Thank you for contributing! 🎉
