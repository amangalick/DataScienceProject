# Getting Started

## Installation

1. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Install development dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```

## Basic Usage

### Load and Process Data

```python
from src.pipeline import Pipeline

# Create pipeline
pipeline = Pipeline()

# Load data
pipeline.load_data('data.csv')

# Clean and process
pipeline.handle_missing_values(strategy='mean')
pipeline.remove_duplicates()
pipeline.normalize_data()

# Save results
pipeline.save_processed_data('output.csv')

# Get summary
summary = pipeline.get_summary()
```

### Work with Individual Components

```python
from src.data_loader import DataLoader
from src.data_processor import DataProcessor

# Load data
data = DataLoader.load_csv('data.csv')

# Process
processor = DataProcessor(data)
processor.handle_missing_values().remove_duplicates()
processed = processor.get_data()

# Get summary
summary = processor.get_summary()
```

### Create Visualizations

```python
from src.visualizer import Visualizer

viz = Visualizer()

# Histogram
viz.histogram(data, 'column_name', bins=30, title='Distribution')

# Scatter plot
viz.scatter_plot(data, 'x_col', 'y_col', title='X vs Y')

# Correlation heatmap
viz.correlation_heatmap(data)
```

## Using Jupyter Notebooks

Launch JupyterLab:

```bash
jupyter lab notebooks/
```

Open `exploration.ipynb` to see a complete example workflow.

## Code Quality

Format and check your code:

```bash
# Format code
black src/

# Check style
flake8 src/

# Run tests
pytest --cov=src
```

## Next Steps

- Review the API reference for detailed function documentation
- Explore examples in the notebooks/exploration.ipynb file
- Run the test suite to understand usage patterns
- Check the source code docstrings for implementation details
