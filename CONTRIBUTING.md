# Contributing to Qiskit Getting Started

Thank you for your interest in contributing to Qiskit Getting Started! 🚀 This project aims to make quantum computing accessible to everyone, and we welcome contributions from developers, researchers, educators, and quantum computing enthusiasts of all levels.

## 🎯 How You Can Contribute

### 🐛 Bug Reports
- Use our [bug report template](.github/ISSUE_TEMPLATE/bug_report.yml)
- Include detailed reproduction steps
- Provide your environment details (Python, Qiskit versions, OS)

### ✨ Feature Requests
- Use our [feature request template](.github/ISSUE_TEMPLATE/feature_request.yml)
- Explain the quantum computing context
- Describe the educational value

### 📝 Code Contributions
- Fork the repository
- Create a feature branch
- Make your changes
- Add tests for new functionality
- Update documentation
- Submit a pull request

### 📚 Documentation
- Improve existing documentation
- Add more examples
- Fix typos and unclear explanations
- Translate content (future)

### 🧪 Testing
- Report issues with existing examples
- Test on different environments
- Suggest improvements to test coverage

## 🚀 Getting Started

### Prerequisites
```bash
# Clone the repository
git clone https://github.com/yuis-ice/qiskit-getting-started.git
cd qiskit-getting-started

# Install dependencies
pip install -r requirements.txt

# Run tests to ensure everything works
python -m pytest tests/ -v
```

### Development Workflow

1. **Fork and Clone**
   ```bash
   git clone https://github.com/your-username/qiskit-getting-started.git
   cd qiskit-getting-started
   ```

2. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

3. **Make Changes**
   - Follow the existing code style
   - Add docstrings to new functions
   - Include type hints where appropriate
   - Add comments for complex quantum operations

4. **Test Your Changes**
   ```bash
   # Run existing tests
   python -m pytest tests/ -v
   
   # Test your examples manually
   python examples/your_new_example.py
   ```

5. **Commit and Push**
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   git push origin feature/your-feature-name
   ```

6. **Create Pull Request**
   - Use our pull request template
   - Provide clear description
   - Link related issues

## 📋 Code Guidelines

### Python Style
- Follow PEP 8 style guidelines
- Use meaningful variable names
- Keep functions focused and small
- Add docstrings for all public functions

### Quantum Computing Best Practices
```python
# Good: Clear quantum operation with comments
def create_bell_state():
    """Create a Bell state demonstrating quantum entanglement."""
    qc = QuantumCircuit(2, 2)
    qc.h(0)      # Create superposition
    qc.cx(0, 1)  # Create entanglement
    qc.measure_all()
    return qc

# Good: Descriptive variable names
bell_state_circuit = create_bell_state()
measurement_results = run_circuit(bell_state_circuit)

# Avoid: Unclear variable names
qc = create_bell_state()
results = run_circuit(qc)
```

### Documentation Standards
- Include docstrings for all functions
- Explain quantum concepts in comments
- Provide usage examples
- Link to relevant quantum computing resources

### Testing Requirements
- Add unit tests for new functions
- Test both success and error cases
- Include integration tests for examples
- Verify quantum circuit behavior

## 🧮 Quantum Computing Contributions

### Educational Focus
This project prioritizes education. When contributing:

- **Explain concepts**: Add comments explaining quantum phenomena
- **Provide context**: Link to quantum computing theory
- **Use examples**: Include practical, runnable examples
- **Progressive complexity**: Start simple, build to advanced

### Code Examples
```python
def demonstrate_superposition():
    """
    Demonstrates quantum superposition.
    
    Superposition allows a qubit to exist in a combination of |0⟩ and |1⟩ states
    simultaneously. This is fundamentally different from classical bits which
    must be either 0 or 1.
    
    Returns:
        QuantumCircuit: A circuit that creates superposition
    """
    qc = QuantumCircuit(1, 1)
    
    # Apply Hadamard gate to create superposition: |0⟩ → (|0⟩ + |1⟩)/√2
    qc.h(0)
    
    # Measure to collapse the superposition
    qc.measure(0, 0)
    
    return qc
```

## 🏷️ Issue Labels

We use these labels to categorize contributions:

- `bug` - Something isn't working
- `enhancement` - New feature or improvement
- `documentation` - Documentation improvements
- `good-first-issue` - Good for newcomers
- `help-wanted` - Extra attention needed
- `quantum-algorithm` - New quantum algorithm
- `beginner-friendly` - Suitable for quantum computing beginners
- `advanced` - Requires deep quantum knowledge

## 💬 Communication

- **GitHub Discussions**: For questions and general discussion
- **Issues**: For bugs and feature requests
- **Pull Requests**: For code contributions
- **Code Reviews**: We provide constructive feedback

## 🧪 Testing Your Contributions

Before submitting:

1. **Run all tests**:
   ```bash
   python -m pytest tests/ -v
   ```

2. **Test examples manually**:
   ```bash
   python examples/hello_quantum.py
   python examples/bell_states.py
   ```

3. **Check for quantum circuit correctness**:
   - Verify expected measurement outcomes
   - Test with different shot counts
   - Ensure quantum concepts are demonstrated correctly

4. **Documentation test**:
   ```bash
   jupyter notebook notebooks/qiskit_introduction.ipynb
   # Run all cells to ensure they work
   ```

## 🎓 Learning Resources

New to quantum computing? Check these out:

- [Qiskit Textbook](https://qiskit.org/textbook/)
- [IBM Quantum Experience](https://quantum-computing.ibm.com/)
- [Qiskit Documentation](https://qiskit.org/documentation/)
- Our own examples in the `examples/` directory

## Contributor License Agreement (CLA)

By submitting a pull request or contribution, you agree to the following:

> You grant the project founder a **non-exclusive, irrevocable, worldwide, royalty-free license** to use, modify, sublicense, and relicense your contribution, including the right to incorporate it into dual-licensed or commercial versions of the project.

This ensures that the project can grow sustainably while preserving creator rights.  
If you are contributing on behalf of a company or organization, please contact us in advance.

## 🎉 Recognition

Contributors will be:
- Listed in our contributors section
- Mentioned in release notes for significant contributions
- Given credit in documentation for major features

## 📞 Questions?

- 💬 [Start a discussion](https://github.com/yuis-ice/qiskit-getting-started/discussions)
- 📧 Contact: jobs.fumiya@pm.me
- �� [Report bugs](https://github.com/yuis-ice/qiskit-getting-started/issues)

Thank you for helping make quantum computing more accessible! 🌟
