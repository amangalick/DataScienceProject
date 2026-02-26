# Testing Guide

## Running Tests

### All Tests

```bash
pytest
```

### Tests with Verbose Output

```bash
pytest tests/test_pipeline.py -v
```

### Tests with Coverage Report

```bash
pytest --cov=src --cov-report=html
```

### Specific Test

```bash
pytest tests/test_pipeline.py::TestDataLoader::test_load_csv -v
```

## Test Structure

Tests are organized by module:

- `TestDataLoader` - Tests for data loading functionality
- `TestDataProcessor` - Tests for data processing operations
- `TestVisualizerImport` - Tests for visualizer initialization
- `TestPipeline` - Tests for pipeline orchestration

## Test Coverage

The test suite covers:

✓ Loading CSV files
✓ Handling missing values (drop, mean, median, forward fill)
✓ Removing duplicates
✓ Normalizing columns
✓ Method chaining
✓ Data processing pipeline
✓ Error handling
✓ Data persistence

## Writing New Tests

Add tests to `tests/test_pipeline.py`:

```python
def test_my_feature(sample_data):
    """Test description."""
    processor = DataProcessor(sample_data)
    result = processor.my_method()
    assert expected_condition
```

Use the `sample_data` fixture for test data.

## Continuous Integration

Tests should pass before committing:

```bash
black src/ && flake8 src/ && pytest
```
