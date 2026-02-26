"""Data loading module for the analysis pipeline."""

import pandas as pd
from pathlib import Path
from typing import Union
import logging

logger = logging.getLogger(__name__)


class DataLoader:
    """Load data from various file formats."""

    @staticmethod
    def load_csv(filepath: Union[str, Path], **kwargs) -> pd.DataFrame:
        """
        Load data from CSV file.

        Args:
            filepath: Path to CSV file
            **kwargs: Additional arguments to pass to pd.read_csv()

        Returns:
            DataFrame with loaded data
        """
        logger.info(f"Loading CSV file: {filepath}")
        try:
            data = pd.read_csv(filepath, **kwargs)
            logger.info(f"Successfully loaded {len(data)} rows")
            return data
        except FileNotFoundError:
            logger.error(f"File not found: {filepath}")
            raise
        except Exception as e:
            logger.error(f"Error loading file: {e}")
            raise

    @staticmethod
    def load_multiple_csv(
        directory: Union[str, Path], pattern: str = "*.csv"
    ) -> pd.DataFrame:
        """
        Load and concatenate multiple CSV files.

        Args:
            directory: Directory containing CSV files
            pattern: Glob pattern for file matching

        Returns:
            Concatenated DataFrame
        """
        directory = Path(directory)
        files = list(directory.glob(pattern))
        logger.info(f"Found {len(files)} CSV files in {directory}")

        if not files:
            raise FileNotFoundError(
                f"No files matching '{pattern}' found in {directory}"
            )

        dataframes = [pd.read_csv(f) for f in files]
        return pd.concat(dataframes, ignore_index=True)

    @staticmethod
    def save_data(data: pd.DataFrame, filepath: Union[str, Path], **kwargs) -> None:
        """
        Save DataFrame to CSV file.

        Args:
            data: DataFrame to save
            filepath: Path where to save the file
            **kwargs: Additional arguments to pass to pd.to_csv()
        """
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        logger.info(f"Saving data to {filepath}")
        data.to_csv(filepath, index=False, **kwargs)
        logger.info("Data saved successfully")
