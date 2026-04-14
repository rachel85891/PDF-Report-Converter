"""Validation utilities for attendance DataFrame invariants.

Functions:
- validate(df) -> (bool, issues_list)
"""
from typing import Tuple, List
import pandas as pd


def validate(df: pd.DataFrame) -> Tuple[bool, List[str]]:
    """Run a set of invariant checks on the DataFrame.

    Returns (is_valid, issues).
    """
    issues = []
    # Placeholder checks
    if df.empty:
        issues.append('empty_dataframe')
    return (len(issues) == 0), issues
