# Contributing to Adaptive Content Optimizer

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](../../issues)
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs. actual behavior
   - System information (OS, Python version, Ollama version)
   - Relevant logs or error messages

### Suggesting Enhancements

1. Check existing [Issues](../../issues) and [Pull Requests](../../pulls)
2. Create a new issue describing:
   - The enhancement and its benefits
   - Potential implementation approach
   - Any breaking changes

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass (`pytest tests/ -v`)
6. Update documentation as needed
7. Commit with clear messages (`git commit -m 'Add amazing feature'`)
8. Push to your fork (`git push origin feature/amazing-feature`)
9. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ADv-Agent.git
cd ADv-Agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install dependencies (including dev dependencies)
pip install -r requirements.txt
pip install pytest black flake8 mypy

# Install Ollama and pull model
ollama pull qwen2.5-coder:14b
```

## Code Style

### Python Style Guide

- Follow [PEP 8](https://pep8.org/)
- Use type hints for all functions
- Maximum line length: 100 characters
- Use docstrings for all public methods

### Formatting

```bash
# Format code with black
black *.py

# Check with flake8
flake8 *.py --max-line-length=100

# Type checking with mypy
mypy *.py
```

### Example

```python
def evaluate_content(
    content: str,
    weights: Optional[Dict[str, float]] = None
) -> Dict[str, float]:
    """
    Evaluate content quality across multiple metrics.
    
    Args:
        content: Text content to evaluate
        weights: Optional custom metric weights
        
    Returns:
        Dictionary of metric scores (0.0-1.0)
        
    Raises:
        ValueError: If content is empty
    """
    if not content:
        raise ValueError("Content cannot be empty")
    
    # Implementation...
    return metrics
```

## Testing

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_feedback_simulator.py -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

### Writing Tests

- Place tests in `tests/` directory
- Name test files `test_*.py`
- Name test functions `test_*`
- Use descriptive test names
- Mock external dependencies (LLM calls)

### Example Test

```python
def test_feedback_simulator_evaluates_all_metrics():
    """Test that evaluate returns all expected metrics"""
    simulator = FeedbackSimulator()
    content = "Test product description"
    
    metrics = simulator.evaluate(content)
    
    assert 'readability' in metrics
    assert 'engagement' in metrics
    assert 'sentiment' in metrics
    assert 'clarity' in metrics
    assert 0.0 <= metrics['composite_score'] <= 1.0
```

## Documentation

### Docstrings

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Longer description if needed, explaining the purpose,
    behavior, and any important details.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When param1 is empty
        TypeError: When param2 is negative
        
    Example:
        >>> function_name("test", 42)
        True
    """
```

### README Updates

When adding features:
- Update relevant sections in README.md
- Add examples if applicable
- Update architecture diagrams if needed

## Areas for Contribution

### High Priority

1. **Real Feedback Integration**
   - Connect to analytics APIs
   - Implement A/B testing framework
   - Add user survey integration

2. **Additional Metrics**
   - SEO optimization score
   - Brand voice consistency
   - Accessibility metrics
   - Multilingual support

3. **Performance Optimization**
   - Caching layer for LLM responses
   - Parallel evaluation of metrics
   - Batch processing for multiple products

### Medium Priority

1. **Multi-Model Support**
   - OpenAI API integration
   - Anthropic Claude integration
   - Model ensemble voting

2. **Enhanced Visualization**
   - Real-time progress dashboard
   - Interactive metric exploration
   - Strategy evolution visualization

3. **Extended Use Cases**
   - Code generation with test feedback
   - Data cleaning workflows
   - Report generation

### Low Priority

1. **UI Improvements**
   - Web interface (Gradio/Streamlit)
   - CLI enhancements (better progress bars)
   - Configuration wizard

2. **Documentation**
   - Video tutorials
   - More examples
   - API reference

## Code Review Process

### For Contributors

- Respond to review comments promptly
- Make requested changes in new commits
- Keep PR scope focused (one feature per PR)
- Update PR description if scope changes

### For Reviewers

- Be constructive and respectful
- Focus on code quality, not style preferences
- Test the changes locally
- Approve when satisfied

## Release Process

1. Update version in `setup.py` (if applicable)
2. Update CHANGELOG.md
3. Create release branch
4. Run full test suite
5. Create GitHub release with notes
6. Merge to main

## Questions?

- Open a [Discussion](../../discussions)
- Join our community chat (if available)
- Email maintainers (if listed)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to making autonomous LLM systems more accessible!** 🚀
