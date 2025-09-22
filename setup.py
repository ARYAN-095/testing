from setuptools import setup, find_packages

setup(
    name="pro-actions-testing-ground",
    version="1.0.0",
    description="A testing ground for GitHub Actions workflows",
    author="Aryan",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.21.0",
        "pandas>=1.3.0",
        "matplotlib>=3.4.0",
        "scipy>=1.7.0",
        "requests>=2.25.0",
        "pytest>=6.0.0",
        "pytest-cov>=2.12.0",
        "flake8>=3.9.0",
        "black>=21.0.0",
        "mypy>=0.910",
    ],
    extras_require={
        "dev": [
            "pytest-xdist>=2.3.0",
            "pytest-mock>=3.6.0",
            "coverage>=5.5",
        ]
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
)