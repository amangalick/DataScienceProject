# Data Analysis Pipeline - Project Instructions

## Project Overview
A Python pipeline for processing and visualizing large datasets with best practices for testing and documentation.

## Key Features
- Modular data processing pipeline
- Automated testing with pytest
- Jupyter notebooks for exploration
- Comprehensive documentation with Sphinx
- Code quality tools (black, flake8)

## Technology Stack
- Python 3.8+
- Pandas for data manipulation
- Matplotlib for visualization
- Jupyter for interactive analysis
- pytest for testing

## Setup Instructions
1. Create and activate virtual environment: `python -m venv venv` then `source venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. For development: `pip install -e ".[dev]"`
4. Run tests: `pytest`
5. Launch Jupyter: `jupyter lab notebooks/`

## Project Structure
- `src/` - Main pipeline modules
- `tests/` - Test files
- `notebooks/` - Jupyter notebooks for exploration
- `data/` - Data files (raw and processed)
- `docs/` - Documentation

## Development Workflow
1. Write code in `src/`
2. Create tests in `tests/`
3. Format code: `black src/`
4. Check style: `flake8 src/`
5. Run tests: `pytest --cov=src`
6. Document in notebooks and `docs/`
