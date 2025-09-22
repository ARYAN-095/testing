# Pro Actions Testing Ground

A comprehensive testing project designed to create GitHub Actions workflows that take 2-3 minutes to run. This project includes computationally intensive tasks, machine learning operations, network simulations, and comprehensive testing suites.

## 🚀 Features

- **Data Processing**: Large-scale data generation, statistical analysis, and matrix operations
- **Machine Learning**: Custom ML model training with gradient descent
- **Network Operations**: Web scraping simulation and network testing
- **Comprehensive Testing**: Unit tests, integration tests, and performance benchmarks
- **CI/CD Pipeline**: Multi-job GitHub Actions workflow with realistic CI operations

## 📁 Project Structure

```
pro-actions-testing-ground/
├── src/pro_actions/          # Source code
│   ├── data_processor.py     # Data processing utilities
│   ├── ml_utils.py          # Machine learning utilities
│   └── network_utils.py     # Network operation utilities
├── tests/                   # Test suites
│   ├── test_data_processor.py
│   ├── test_ml_utils.py
│   ├── test_network_utils.py
│   └── test_performance.py  # Performance & stress tests
├── .github/workflows/       # CI/CD workflows
│   └── ci-pipeline.yml      # Main CI pipeline (2-3 min runtime)
├── requirements.txt         # Python dependencies
├── setup.py                # Package setup
├── pyproject.toml          # Build configuration
└── run_demo.py             # Demo script
```

## 🔧 Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd pro-actions-testing-ground
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install in development mode:**
   ```bash
   pip install -e .
   ```

## 🏃‍♂️ Running the Project

### Local Demo
Run the comprehensive computational demo:
```bash
python run_demo.py
```

### Individual Modules
```bash
# Data processing
python -m pro_actions.data_processor

# Machine learning pipeline
python -m pro_actions.ml_utils

# Network operations
python -m pro_actions.network_utils
```

### Running Tests
```bash
# All tests
pytest tests/

# Unit tests only
pytest tests/ -m "not slow"

# Performance tests
pytest tests/test_performance.py -m slow

# With coverage
pytest tests/ --cov=src --cov-report=html
```

## 🔄 GitHub Actions Workflow

The CI pipeline includes multiple jobs designed to take 2-3 minutes total:

### Job Breakdown:
1. **Setup & Lint** (~30s): Environment setup, code formatting, linting
2. **Unit Tests** (~45s): Parallel testing across Python versions
3. **Computational Tests** (~60s): Performance tests and benchmarks
4. **Integration Tests** (~30s): End-to-end workflow testing
5. **Build & Package** (~20s): Package building and validation
6. **Security Scan** (~15s): Dependency and security analysis
7. **Deploy Staging** (~40s): Simulated deployment with health checks

### Workflow Features:
- **Matrix Strategy**: Tests across Python 3.8, 3.9, 3.10
- **Conditional Execution**: Performance tests only on specific triggers
- **Artifact Upload**: Build artifacts and documentation
- **Environment Protection**: Staging deployment with approvals
- **Comprehensive Reporting**: Detailed logs and reports

## 🧪 What Makes It Take Time

### Computational Operations:
- **Large Dataset Processing**: 50K+ record generation and analysis
- **Matrix Operations**: 800x800 matrix multiplications and eigenvalue calculations
- **Monte Carlo Simulations**: 30K+ iterations for π estimation
- **ML Training**: 500 epochs of gradient descent training
- **Network Simulations**: 20+ URL scraping with realistic delays

### CI Pipeline Delays:
- **Dependency Installation**: Installing NumPy, Pandas, SciPy, etc.
- **Multiple Test Suites**: Comprehensive test coverage
- **Build Processes**: Source and wheel distribution generation
- **Parallel Jobs**: Multiple Python versions and test categories
- **Simulated Deployments**: Realistic deployment scenarios with health checks

## 📊 Performance Metrics

Typical execution times:
- **Local Demo**: 3-5 minutes
- **CI Pipeline**: 2-3 minutes (parallel execution)
- **Full Test Suite**: 1-2 minutes
- **Performance Tests**: 30-60 seconds

## 🔬 Testing Strategy

### Test Categories:
- **Unit Tests**: Individual component testing
- **Integration Tests**: Cross-component interactions
- **Performance Tests**: Benchmarking and stress testing
- **Slow Tests**: Long-running computational validation

### Test Markers:
```bash
pytest -m "slow"          # Run slow tests only
pytest -m "not slow"      # Skip slow tests
pytest -m "integration"   # Run integration tests
pytest -m "performance"   # Run performance tests
```

## 🛠️ Configuration Files

- **pyproject.toml**: Modern Python packaging and tool configuration
- **setup.py**: Traditional setup for backward compatibility
- **pytest.ini**: Test configuration and markers
- **.flake8**: Linting configuration
- **requirements.txt**: Production dependencies

## 🎯 Use Cases

This project is perfect for:
- **CI/CD Testing**: Validating GitHub Actions workflows
- **Performance Benchmarking**: Testing runner capabilities
- **Educational Purposes**: Learning CI/CD best practices
- **Load Testing**: Understanding resource limitations
- **Timing Validation**: Ensuring workflows meet time requirements

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure CI pipeline passes
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.

## 🔗 Links

- **GitHub Actions Documentation**: https://docs.github.com/actions
- **Python Packaging**: https://packaging.python.org/
- **Pytest Documentation**: https://docs.pytest.org/