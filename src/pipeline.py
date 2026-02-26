"""Main pipeline orchestrator for the analysis pipeline."""

import logging
from typing import Optional
import pandas as pd
from src.data_loader import DataLoader
from src.data_processor import DataProcessor
from src.visualizer import Visualizer

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class Pipeline:
    """Orchestrate the complete data analysis pipeline."""

    def __init__(self):
        """Initialize the pipeline."""
        self.loader = DataLoader()
        self.processor: Optional[DataProcessor] = None
        self.visualizer = Visualizer()
        self.data: Optional[pd.DataFrame] = None
        logger.info("Pipeline initialized")

    def load_data(self, filepath: str, **kwargs) -> "Pipeline":
        """
        Load data from file.

        Args:
            filepath: Path to data file
            **kwargs: Additional arguments for DataLoader

        Returns:
            Self for method chaining
        """
        self.data = self.loader.load_csv(filepath, **kwargs)
        logger.info(f"Data loaded: {self.data.shape}")
        return self

    def process_data(self, **kwargs) -> "Pipeline":
        """
        Initialize data processor.

        Args:
            **kwargs: Arguments to pass to processing methods

        Returns:
            Self for method chaining
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        self.processor = DataProcessor(self.data)
        logger.info("Data processor initialized")
        return self

    def handle_missing_values(self, strategy: str = "drop", **kwargs) -> "Pipeline":
        """
        Handle missing values.

        Args:
            strategy: Strategy for handling missing values
            **kwargs: Additional arguments

        Returns:
            Self for method chaining
        """
        if self.processor is None:
            self.process_data()

        self.processor.handle_missing_values(strategy, **kwargs)
        self.data = self.processor.get_data()
        return self

    def remove_duplicates(self, **kwargs) -> "Pipeline":
        """
        Remove duplicate rows.

        Args:
            **kwargs: Additional arguments

        Returns:
            Self for method chaining
        """
        if self.processor is None:
            self.process_data()

        self.processor.remove_duplicates(**kwargs)
        self.data = self.processor.get_data()
        return self

    def normalize_data(self, columns: Optional[list] = None) -> "Pipeline":
        """
        Normalize data columns.

        Args:
            columns: List of columns to normalize

        Returns:
            Self for method chaining
        """
        if self.processor is None:
            self.process_data()

        self.processor.normalize_columns(columns)
        self.data = self.processor.get_data()
        return self

    def save_processed_data(self, filepath: str, **kwargs) -> "Pipeline":
        """
        Save processed data.

        Args:
            filepath: Path where to save data
            **kwargs: Additional arguments

        Returns:
            Self for method chaining
        """
        self.loader.save_data(self.data, filepath, **kwargs)
        return self

    def get_summary(self) -> dict:
        """
        Get data summary.

        Returns:
            Dictionary with summary information
        """
        if self.processor is None:
            self.process_data()

        return self.processor.get_summary()

    def visualize_column(
        self, column: str, plot_type: str = "histogram", **kwargs
    ) -> "Pipeline":
        """
        Visualize a column.

        Args:
            column: Column name
            plot_type: Type of plot ('histogram', 'scatter', 'line')
            **kwargs: Additional arguments for visualizer

        Returns:
            Self for method chaining
        """
        if plot_type == "histogram":
            self.visualizer.histogram(self.data, column, **kwargs)
        else:
            logger.warning(f"Plot type '{plot_type}' not yet implemented")

        return self

    def get_data(self) -> pd.DataFrame:
        """
        Get processed data.

        Returns:
            Processed DataFrame
        """
        return self.data
