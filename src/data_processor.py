"""Data processing module for the analysis pipeline."""

import pandas as pd
import numpy as np
import logging
from typing import List, Optional, Callable

logger = logging.getLogger(__name__)


class DataProcessor:
    """Perform data cleaning and transformation operations."""

    def __init__(self, data: pd.DataFrame):
        """
        Initialize processor with data.

        Args:
            data: DataFrame to process
        """
        self.data = data.copy()
        self.original_data = data.copy()
        logger.info(
            f"Initialized processor with {len(data)} rows, {len(data.columns)} columns"
        )

    def handle_missing_values(
        self, strategy: str = "drop", **kwargs
    ) -> "DataProcessor":
        """
        Handle missing values in the data.

        Args:
            strategy: 'drop', 'mean', 'median', or 'forward_fill'
            **kwargs: Additional arguments for the strategy

        Returns:
            Self for method chaining
        """
        initial_shape = self.data.shape
        logger.info(f"Handling missing values with strategy: {strategy}")

        if strategy == "drop":
            self.data = self.data.dropna(**kwargs)
        elif strategy == "mean":
            self.data = self.data.fillna(self.data.mean(numeric_only=True))
        elif strategy == "median":
            self.data = self.data.fillna(self.data.median(numeric_only=True))
        elif strategy == "forward_fill":
            self.data = self.data.fillna(method="ffill")
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

        logger.info(f"Shape changed from {initial_shape} to {self.data.shape}")
        return self

    def remove_duplicates(self, subset: Optional[List[str]] = None) -> "DataProcessor":
        """
        Remove duplicate rows.

        Args:
            subset: Column names to consider for identifying duplicates

        Returns:
            Self for method chaining
        """
        initial_count = len(self.data)
        self.data = self.data.drop_duplicates(subset=subset)
        removed = initial_count - len(self.data)
        logger.info(f"Removed {removed} duplicate rows")
        return self

    def normalize_columns(self, columns: Optional[List[str]] = None) -> "DataProcessor":
        """
        Normalize numeric columns to 0-1 range.

        Args:
            columns: List of column names to normalize. If None, all numeric columns are normalized.

        Returns:
            Self for method chaining
        """
        if columns is None:
            columns = self.data.select_dtypes(include=[np.number]).columns.tolist()

        logger.info(f"Normalizing columns: {columns}")
        for col in columns:
            if col in self.data.columns:
                min_val = self.data[col].min()
                max_val = self.data[col].max()
                if max_val > min_val:
                    self.data[col] = (self.data[col] - min_val) / (max_val - min_val)

        return self

    def apply_custom_transformation(
        self, func: Callable[[pd.DataFrame], pd.DataFrame]
    ) -> "DataProcessor":
        """
        Apply a custom transformation function.

        Args:
            func: Function that takes and returns a DataFrame

        Returns:
            Self for method chaining
        """
        logger.info("Applying custom transformation")
        self.data = func(self.data)
        return self

    def get_data(self) -> pd.DataFrame:
        """
        Get the processed data.

        Returns:
            Processed DataFrame
        """
        return self.data

    def get_summary(self) -> dict:
        """
        Get summary statistics.

        Returns:
            Dictionary with summary information
        """
        return {
            "shape": self.data.shape,
            "dtypes": self.data.dtypes.to_dict(),
            "missing_values": self.data.isnull().sum().to_dict(),
            "duplicates": self.data.duplicated().sum(),
        }
