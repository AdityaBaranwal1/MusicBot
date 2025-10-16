# Contributing to AuralMind

Thank you for your interest in contributing to AuralMind! This document provides guidelines for contributing.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please be respectful and constructive in all interactions.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork**:
   ```bash
   git clone https://github.com/yourusername/auralmind.git
   cd auralmind
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # Windows PowerShell
   ```
4. **Install development dependencies**:
   ```bash
   pip install -e ".[dev,audio,ml,notebooks]"
   ```

## Development Workflow

### Branch Naming
- Feature: `feature/descriptive-name`
- Bug fix: `fix/issue-description`
- Documentation: `docs/topic`

### Before Submitting a PR

1. **Run code quality checks**:
   ```bash
   black src/ tests/
   flake8 src/ tests/
   mypy src/
   ```

2. **Run tests**:
   ```bash
   pytest tests/ -v
   pytest tests/ --cov=src
   ```

3. **Update documentation** if necessary

### Code Style

- Follow PEP 8
- Use Black for formatting (line length: 100)
- Include type hints in function signatures
- Add docstrings to all public functions and classes
- Write descriptive commit messages

### Testing

- Write tests for all new features
- Aim for >80% code coverage
- Use pytest with fixtures for common test setup
- Mark slow tests with `@pytest.mark.slow`
- Mark GPU-dependent tests with `@pytest.mark.gpu`

### Commit Messages

```
[TYPE] Brief description

Longer explanation if needed. Reference issues with #123.

- Bullet point for changes
- Another change
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `chore`

## Pull Request Process

1. Update `README.md` with any new features or usage changes
2. Include a clear description of what the PR addresses
3. Reference any related issues
4. Request review from maintainers
5. Address review comments
6. Ensure all CI checks pass

## Areas for Contribution

### High Priority
- [ ] Feature extraction module completion
- [ ] Semantic tagging implementation
- [ ] LLM fine-tuning pipeline
- [ ] Comprehensive testing
- [ ] Performance optimization

### Nice to Have
- [ ] Additional audio format support
- [ ] Real-time streaming
- [ ] Multi-language generation
- [ ] Web UI
- [ ] API documentation
- [ ] Example notebooks

## Reporting Issues

When reporting bugs:
1. Use a clear, descriptive title
2. Provide a minimal code example to reproduce
3. Describe the expected vs actual behavior
4. Include system information (OS, Python version, device type)
5. Attach any relevant error traces

## Questions?

- Open a GitHub Discussion
- Check existing documentation
- Review similar issues and PRs
- Contact maintainers directly

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Happy coding! 🎧
