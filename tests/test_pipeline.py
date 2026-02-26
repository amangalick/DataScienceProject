"""Tests for the data analysis pipeline."""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import os

from src.data_loader import DataLoader
from src.data_processor import DataProcessor
from src.visualizer import Visualizer
from src.pipeline import Pipeline


@pytest.fixture
def sample_data():
    """Create sample data for testing."""
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "value1": [10.5, 20.3, 15.7, 30.2, 25.1],
        "value2": [100, 200, np.nan, 400, 500],
        "category": ["A", "B", "A", "C", "B"],
    })


@pytest.fixture
def temp_csv_file(sample_data):
    """Create a temporary CSV file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        sample_data.to_csv(f.name, index=False)
        yield f.name
    os.unlink(f.name)


class TestDataLoader:
    """Tests for DataLoader class."""

    def test_load_csv(self, temp_csv_file):
        """Test loading CSV file."""
        data = DataLoader.load_csv(temp_csv_file)
        assert isinstance(data, pd.DataFrame)
        assert len(data) == 5
        assert list(data.columns) == ["id", "value1", "value2", "category"]

    def test_load_nonexistent_file(self):
        """Test loading nonexistent file raises error."""
        with pytest.raises(FileNotFoundError):
            DataLoader.load_csv("nonexistent_file.csv")

    def test_save_data(self, sample_data):
        """Test saving data."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "test_output.csv"
            DataLoader.save_data(sample_data, filepath)
            assert filepath.exists()

            loaded = pd.read_csv(filepath)
            assert len(loaded) == len(sample_data)


class TestDataProcessor:
    """Tests for DataProcessor class."""

    def test_initialization(self, sample_data):
        """Test processor initialization."""
        processor = DataProcessor(sample_data)
        assert len(processor.data) == len(sample_data)

    def test_handle_missing_values_drop(self, sample_data):
        """Test handling missing values with drop strategy."""
        processor = DataProcessor(sample_data)
        processor.handle_missing_values(strategy="drop")
        assert len(processor.data) == 4  # One row with NaN removed

    def test_handle_missing_values_mean(self, sample_data):
        """Test handling missing values with mean strategy."""
        processor = DataProcessor(sample_data)
        processor.handle_missing_values(strategy="mean")
        assert processor.data["value2"].isnull().sum() == 0

    def test_remove_duplicates(self):
        """Test removing duplicates."""
        data = pd.DataFrame({
            "a": [1, 2, 2, 3],
            "b": [4, 5, 5, 6],
        })
        processor = DataProcessor(data)
        processor.remove_duplicates()
        assert len(processor.data) == 3

    def test_normalize_columns(self, sample_data):
        """Test column normalization."""
        processor = DataProcessor(sample_data)
        processor.normalize_columns(columns=["value1"])
        assert processor.data["value1"].min() >= 0
        assert processor.data["value1"].max() <= 1

    def test_method_chaining(self, sample_data):
        """Test method chaining."""
        processor = DataProcessor(sample_data)
        result = processor.handle_missing_values().remove_duplicates().normalize_columns()
        assert isinstance(processor.data, pd.DataFrame)

    def test_get_summary(self, sample_data):
        """Test getting summary statistics."""
        processor = DataProcessor(sample_data)
        summary = processor.get_summary()
        assert "shape" in summary
        assert "dtypes" in summary
        assert "missing_values" in summary


class TestVisualizerImport:
    """Tests for Visualizer class initialization."""

    def test_visualizer_initialization(self):
        """Test visualizer initialization."""
        viz = Visualizer(figsize=(10, 8), style="default")
        assert viz.figsize == (10, 8)


class TestPipeline:
    """Tests for Pipeline class."""

    def test_pipeline_initialization(self):
        """Test pipeline initialization."""
        pipeline = Pipeline()
        assert pipeline.loader is not None
        assert pipeline.visualizer is not None

    def test_pipeline_load_data(self, temp_csv_file):
        """Test data loading in pipeline."""
        pipeline = Pipeline()
        pipeline.load_data(temp_csv_file)
        assert pipeline.data is not None
        assert len(pipeline.data) == 5

    def test_pipeline_processing(self, temp_csv_file):
        """Test pipeline processing."""
        pipeline = Pipeline()
        pipeline.load_data(temp_csv_file)
        pipeline.process_data()
        assert pipeline.processor is not None

    def test_pipeline_handle_missing(self, temp_csv_file):
        """Test handling missing values in pipeline."""
        pipeline = Pipeline()
        pipeline.load_data(temp_csv_file)
        pipeline.handle_missing_values(strategy="mean")
        assert pipeline.data["value2"].isnull().sum() == 0

    def test_pipeline_chaining(self, temp_csv_file):
        """Test pipeline method chaining."""
        pipeline = Pipeline()
        pipeline.load_data(temp_csv_file).handle_missing_values().remove_duplicates()
        assert pipeline.data is not None

    def test_pipeline_save_processed_data(self, temp_csv_file):
        """Test saving processed data."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / "output.csv"
            pipeline = Pipeline()
            pipeline.load_data(temp_csv_file)
            pipeline.handle_missing_values()
            pipeline.save_processed_data(str(output_path))
            assert output_path.exists()

    def test_pipeline_get_summary(self, temp_csv_file):
        """Test getting pipeline summary."""
        pipeline = Pipeline()
        pipeline.load_data(temp_csv_file)
        summary = pipeline.get_summary()
        assert "shape" in summary


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
