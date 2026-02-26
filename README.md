# Data Analysis Pipeline

A comprehensive Python pipeline for processing and visualizing large datasets with best practices for testing and documentation.

## Features

- **Modular Pipeline Architecture**: Separate components for data loading, processing, visualization, and orchestration
- **Automated Testing**: Comprehensive test suite using pytest with coverage reporting
- **Jupyter Notebooks**: Interactive exploration and analysis notebooks
- **Comprehensive Documentation**: Sphinx-based documentation
- **Code Quality Tools**: Integration with black (formatting) and flake8 (linting)
- **Data Processing**: Handle missing values, remove duplicates, normalize data
- **Visualization**: Create histograms, scatter plots, line charts, and correlation heatmaps
- **Logging**: Built-in logging for pipeline operations

## Technology Stack

- **Python 3.8+** - Core language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Data visualization
- **Jupyter/JupyterLab** - Interactive notebooks
- **pytest** - Testing framework
- **black** - Code formatting
- **flake8** - Code linting
- **Sphinx** - Documentation generation

## Project Structure

```
DataScienceProj/
├── src/                      # Main pipeline modules
│   ├── __init__.py
│   ├── data_loader.py       # Data loading utilities
│   ├── data_processor.py    # Data processing and cleaning
│   ├── visualizer.py        # Visualization utilities
│   └── pipeline.py          # Main pipeline orchestrator
├── tests/                    # Test files
│   ├── conftest.py
│   └── test_pipeline.py
├── notebooks/               # Jupyter notebooks
│   └── exploration.ipynb    # Example exploration notebook
├── data/                    # Data files
│   ├── raw/                # Raw data
│   └── processed/          # Processed data
├── docs/                    # Documentation
├── requirements.txt         # Project dependencies
├── setup.py                # Package setup configuration
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## Installation

### 1. Clone or Download the Project

```bash
cd /Users/ahnika/Desktop/DataScienceProj
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install in Development Mode (Optional)

For development with all extras:

```bash
pip install -e ".[dev]"
```

## Quick Start

### Using the Pipeline

```python
from src.pipeline import Pipeline

# Create and run pipeline
pipeline = Pipeline()
pipeline.load_data('path/to/data.csv')
pipeline.handle_missing_values(strategy='mean')
pipeline.remove_duplicates()
pipeline.normalize_data()
pipeline.save_processed_data('path/to/output.csv')

# Get summary
summary = pipeline.get_summary()
print(summary)
```

### Using Individual Components

```python
from src.data_loader import DataLoader
from src.data_processor import DataProcessor
from src.visualizer import Visualizer

# Load data
loader = DataLoader()
data = loader.load_csv('data.csv')

# Process data
processor = DataProcessor(data)
processor.handle_missing_values(strategy='mean').remove_duplicates().normalize_columns()
processed = processor.get_data()

# Visualize
viz = Visualizer()
viz.histogram(processed, 'column_name')
viz.scatter_plot(processed, 'x_column', 'y_column')
```

## Running Tests

### Run all tests

```bash
pytest
```

### Run tests with coverage

```bash
pytest --cov=src --cov-report=html
```

### Run specific test file

```bash
pytest tests/test_pipeline.py -v
```

## Code Quality

### Format code with black

```bash
black src/
```

### Check code style with flake8

```bash
flake8 src/
```

### Run full quality check

```bash
black src/ && flake8 src/ && pytest --cov=src
```

## Jupyter Notebooks

To launch JupyterLab:

```bash
jupyter lab notebooks/
```

The `exploration.ipynb` notebook demonstrates:
- Data loading and exploration
- Data cleaning and preprocessing
- Data transformation and aggregation
- Statistical analysis
- Data visualization
- Pipeline usage
- Testing

## API Reference

### DataLoader

- `load_csv(filepath, **kwargs)` - Load data from CSV file
- `load_multiple_csv(directory, pattern)` - Load and concatenate multiple CSV files
- `save_data(data, filepath, **kwargs)` - Save DataFrame to CSV

### DataProcessor

- `handle_missing_values(strategy, **kwargs)` - Handle missing values
- `remove_duplicates(subset)` - Remove duplicate rows
- `normalize_columns(columns)` - Normalize numeric columns
- `apply_custom_transformation(func)` - Apply custom transformation
- `get_data()` - Get processed data
- `get_summary()` - Get summary statistics

### Visualizer

- `histogram(data, column, bins, title, save_path)` - Create histogram
- `scatter_plot(data, x, y, title, save_path)` - Create scatter plot
- `line_plot(data, x, y, title, save_path)` - Create line plot
- `correlation_heatmap(data, title, save_path)` - Create correlation heatmap

### Pipeline

- `load_data(filepath, **kwargs)` - Load data
- `process_data(**kwargs)` - Initialize processor
- `handle_missing_values(strategy, **kwargs)` - Handle missing values
- `remove_duplicates(**kwargs)` - Remove duplicates
- `normalize_data(columns)` - Normalize data
- `save_processed_data(filepath, **kwargs)` - Save data
- `get_summary()` - Get summary
- `visualize_column(column, plot_type, **kwargs)` - Visualize column
- `get_data()` - Get processed data

## Development Workflow

1. **Write Code**: Create features in `src/` directory
2. **Write Tests**: Create corresponding tests in `tests/` directory
3. **Format**: Run `black src/` to format code
4. **Lint**: Run `flake8 src/` to check code style
5. **Test**: Run `pytest --cov=src` to run tests with coverage
6. **Document**: Update notebooks and docs

## Best Practices

- Use method chaining in DataProcessor for readable pipelines
- Always handle missing values before processing
- Normalize data when combining features with different scales
- Write tests for all pipeline functions
- Use type hints in function definitions
- Add logging for debugging pipeline operations
- Document custom transformations with docstrings

## Contributing

1. Create a new branch for features
2. Write tests for new functionality
3. Ensure all tests pass: `pytest`
4. Format code: `black src/`
5. Check with flake8: `flake8 src/`
6. Update documentation if needed

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions:
1. Check the Jupyter notebook (exploration.ipynb) for examples
2. Review the test files for usage patterns
3. Check the docstrings in source files

## Future Enhancements

- Add more visualization types (boxplots, violin plots)
- Implement feature engineering utilities
- Add data validation framework
- Create CLI interface
- Add database connectivity
- Implement parallel processing for large datasets

---

**Version**: 1.0.0  
**Created**: February 25, 2026  
**Python**: 3.8+
