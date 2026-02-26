from setuptools import setup, find_packages

setup(
    name="data-analysis-pipeline",
    version="1.0.0",
    description="Python pipeline for processing and visualizing large datasets",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.0.0",
        "numpy>=1.20.0",
        "matplotlib>=3.5.0",
        "jupyter>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=23.0",
            "flake8>=6.0",
            "sphinx>=7.0",
        ],
    },
    python_requires=">=3.8",
)
