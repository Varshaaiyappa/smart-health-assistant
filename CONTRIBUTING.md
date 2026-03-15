# Contributing to Smart Health Assistant

Thank you for your interest in contributing to the Smart Health Assistant project! We welcome contributions from the community and are pleased to have you join us.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting](#issue-reporting)

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Set up the development environment
4. Create a branch for your changes
5. Make your changes
6. Test your changes
7. Submit a pull request

## How to Contribute

### Types of Contributions

We welcome several types of contributions:

- **Bug Reports**: Help us identify and fix issues
- **Feature Requests**: Suggest new features or improvements
- **Code Contributions**: Submit bug fixes or new features
- **Documentation**: Improve or add documentation
- **Testing**: Add or improve test coverage

### Areas for Contribution

- **Machine Learning Models**: Improve existing models or add new ones
- **Frontend Development**: Enhance the user interface and experience
- **Backend API**: Improve API performance and functionality
- **Data Processing**: Optimize data handling and preprocessing
- **Testing**: Increase test coverage and quality
- **Documentation**: Improve project documentation

## Development Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- Git

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend Setup

```bash
cd frontend
npm install
```

### Running Tests

```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests (if available)
cd frontend
npm test
```

## Coding Standards

### Python (Backend)

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and small
- Use meaningful variable and function names

Example:
```python
def predict_disease(symptoms: List[str]) -> Dict[str, Any]:
    """
    Predict disease based on provided symptoms.
    
    Args:
        symptoms: List of symptom strings
        
    Returns:
        Dictionary containing prediction results
    """
    # Implementation here
    pass
```

### JavaScript/React (Frontend)

- Use ES6+ features
- Follow React best practices
- Use functional components with hooks
- Write clear, descriptive component names
- Keep components small and focused

Example:
```javascript
const SymptomSelector = ({ symptoms, onSymptomChange }) => {
  // Component implementation
};
```

### General Guidelines

- Write clear commit messages
- Keep commits atomic and focused
- Add comments for complex logic
- Update documentation when needed
- Ensure backward compatibility

## Testing

### Backend Testing

- Write unit tests for all new functions
- Include integration tests for API endpoints
- Test edge cases and error conditions
- Maintain test coverage above 80%

### Frontend Testing

- Test component rendering
- Test user interactions
- Test API integration
- Use meaningful test descriptions

### Running Tests

```bash
# Run all backend tests
pytest tests/ -v

# Run specific test file
pytest tests/test_models.py -v

# Run with coverage
pytest tests/ --cov=backend --cov-report=html
```

## Pull Request Process

1. **Create a Branch**: Create a feature branch from `main`
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**: Implement your changes following coding standards

3. **Test**: Ensure all tests pass and add new tests if needed

4. **Commit**: Make clear, atomic commits
   ```bash
   git commit -m "Add: New symptom validation feature"
   ```

5. **Push**: Push your branch to your fork
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Pull Request**: Create a pull request with:
   - Clear title and description
   - Reference to related issues
   - Screenshots (if UI changes)
   - Test results

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes
```

## Issue Reporting

### Bug Reports

When reporting bugs, please include:

- **Description**: Clear description of the issue
- **Steps to Reproduce**: Detailed steps to reproduce the bug
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: OS, Python version, browser, etc.
- **Screenshots**: If applicable

### Feature Requests

When requesting features, please include:

- **Description**: Clear description of the feature
- **Use Case**: Why this feature would be useful
- **Proposed Solution**: How you think it should work
- **Alternatives**: Alternative solutions considered

## Development Workflow

1. **Check Issues**: Look for existing issues or create a new one
2. **Discuss**: Discuss the approach with maintainers
3. **Implement**: Develop the solution
4. **Test**: Thoroughly test your changes
5. **Document**: Update documentation as needed
6. **Submit**: Create a pull request

## Getting Help

If you need help:

- Check existing documentation
- Search existing issues
- Create a new issue with the "question" label
- Reach out to maintainers

## Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to Smart Health Assistant! 🏥✨