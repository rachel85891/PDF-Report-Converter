"""Variation service stub: applies deterministic changes based on config.
"""
from typing import Tuple, Dict, Any
import pandas as pd


def apply_variation(df: pd.DataFrame, type_id: str, seed: int, config_path: str) -> Tuple[pd.DataFrame, list]:
    """Apply deterministic variations to df.

    Placeholder implementation: returns copy and empty changes_log.
    """
    return df.copy(), []
