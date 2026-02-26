"""Visualization module for the analysis pipeline."""

import logging
from typing import Optional, List

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # Use non-interactive backend for faster imports
import matplotlib.pyplot as plt  # noqa: E402

logger = logging.getLogger(__name__)


class Visualizer:
    """Create visualizations from data."""

    def __init__(self, figsize: tuple = (12, 6), style: str = "default"):
        """
        Initialize visualizer.

        Args:
            figsize: Figure size as (width, height)
            style: Matplotlib style
        """
        self.figsize = figsize
        plt.style.use(style)
        logger.info(f"Initialized visualizer with figsize={figsize}, style={style}")

    def histogram(
        self,
        data: pd.DataFrame,
        column: str,
        bins: int = 30,
        title: Optional[str] = None,
        save_path: Optional[str] = None,
    ) -> None:
        """
        Create histogram.

        Args:
            data: DataFrame
            column: Column name to plot
            bins: Number of bins
            title: Plot title
            save_path: Path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        data[column].hist(bins=bins, ax=ax, edgecolor="black")
        ax.set_title(title or f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Histogram saved to {save_path}")

        plt.show()

    def scatter_plot(
        self,
        data: pd.DataFrame,
        x: str,
        y: str,
        title: Optional[str] = None,
        save_path: Optional[str] = None,
    ) -> None:
        """
        Create scatter plot.

        Args:
            data: DataFrame
            x: X-axis column
            y: Y-axis column
            title: Plot title
            save_path: Path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        ax.scatter(data[x], data[y], alpha=0.6)
        ax.set_xlabel(x)
        ax.set_ylabel(y)
        ax.set_title(title or f"{x} vs {y}")
        ax.grid(True, alpha=0.3)

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Scatter plot saved to {save_path}")

        plt.show()

    def line_plot(
        self,
        data: pd.DataFrame,
        x: str,
        y: List[str],
        title: Optional[str] = None,
        save_path: Optional[str] = None,
    ) -> None:
        """
        Create line plot.

        Args:
            data: DataFrame
            x: X-axis column
            y: List of Y-axis columns
            title: Plot title
            save_path: Path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        for col in y:
            ax.plot(data[x], data[col], marker="o", label=col)

        ax.set_xlabel(x)
        ax.set_ylabel("Value")
        ax.set_title(title or "Time Series")
        ax.legend()
        ax.grid(True, alpha=0.3)

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Line plot saved to {save_path}")

        plt.show()

    def correlation_heatmap(
        self,
        data: pd.DataFrame,
        title: Optional[str] = None,
        save_path: Optional[str] = None,
    ) -> None:
        """
        Create correlation heatmap.

        Args:
            data: DataFrame with numeric columns
            title: Plot title
            save_path: Path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        numeric_data = data.select_dtypes(include=["number"])
        corr_matrix = numeric_data.corr()

        im = ax.imshow(corr_matrix, cmap="coolwarm", aspect="auto", vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr_matrix.columns)))
        ax.set_yticks(range(len(corr_matrix.columns)))
        ax.set_xticklabels(corr_matrix.columns, rotation=45, ha="right")
        ax.set_yticklabels(corr_matrix.columns)
        ax.set_title(title or "Correlation Matrix")

        # Add colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label("Correlation", rotation=270, labelpad=15)

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Heatmap saved to {save_path}")

        plt.show()
