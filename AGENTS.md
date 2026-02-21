# SoundTransfer Agent Guidelines

## Project Overview
This is an audio-based file transmission system that converts binary data into audio signals for transmission between computers using only audio channels.

## Build, Lint, and Test Commands

### Python Environment Setup
```bash
# Install dependencies
pip install -r requirements.txt  # if exists

# If no requirements.txt, install core dependencies manually
pip install numpy scipy pyaudio
```

### Linting
```bash
# Run Python linter (flake8)
flake8 soundtransfer.py

# Run type checker (mypy)
mypy soundtransfer.py

# Run code formatter (black)
black soundtransfer.py

# Run code formatter (isort) for imports
isort soundtransfer.py
```

### Testing
```bash
# Run all tests (if pytest is configured)
pytest tests/ -v

# Run a single test file
pytest tests/test_soundtransfer.py -v

# Run a specific test function
pytest tests/test_soundtransfer.py::test_function_name -v

# Run with coverage
pytest --cov=soundtransfer tests/ -v
```

## Code Style Guidelines

### Imports
- Use standard library imports first, then third-party imports, then local imports
- Sort imports alphabetically within each category
- Use `import` statements over `from import` when possible
- Group imports with blank lines between standard library, third-party, and local imports

### Formatting
- Follow PEP 8 style guide for Python code
- Use 4 spaces for indentation (no tabs)
- Maximum line length is 88 characters
- Use blank lines to separate functions and classes
- Use spaces around operators and after commas

### Types and Naming Conventions
- Use type hints for all function parameters and return values
- Use `CamelCase` for class names
- Use `snake_case` for functions and variables
- Use `UPPER_CASE` for constants
- Use descriptive names that clearly indicate the purpose

### Error Handling
- Use try-except blocks for potentially failing operations
- Log errors appropriately with meaningful messages
- Raise custom exceptions when appropriate
- Handle resource cleanup using context managers or explicit close methods
- Validate inputs at function boundaries

### Documentation
- Document all classes, functions, and modules with docstrings
- Use Google-style or NumPy-style docstrings
- Include parameter descriptions, return values, and exceptions
- Document complex algorithms with comments explaining the logic