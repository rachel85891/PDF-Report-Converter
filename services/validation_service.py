"""Validation service stub.
"""
from typing import Tuple, List
import pandas as pd


def validate(df: pd.DataFrame) -> Tuple[bool, List[str]]:
    """Run invariant checks and return (is_valid, issues).

    Placeholder: empty DataFrame -> issue, else valid.
    """
    issues = []
    if df.empty:
        issues.append('empty_dataframe')
    return (len(issues) == 0), issues
