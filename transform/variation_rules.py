"""Deterministic variation engine for attendance data.

Provides `apply_variation(df, type_id, seed, config_path)` that returns (df_modified, changes_log).
"""
from typing import Tuple, Dict, Any
import pandas as pd


def apply_variation(df: pd.DataFrame, type_id: str, seed: int, config_path: str) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Apply deterministic rules to DataFrame and return modified DataFrame and changes log.

    This is a placeholder; real implementation should load rules from config_path
    and use `seed` for deterministic RNG.
    """
    changes_log = []
    # Return copy for safety
    return df.copy(), changes_log
