"""Map extracted tables to a canonical pandas DataFrame schema.

Stubs: implement `map_to_schema(extraction, type_id)` returning a pandas DataFrame.
"""
from typing import Dict, Any
import pandas as pd


def map_to_schema(extraction: Dict[str, Any], type_id: str) -> pd.DataFrame:
    """Map extracted data to a canonical schema DataFrame.

    Fields should include at least: date, start_time, end_time, duration_hours, note
    """
    # Empty dataframe placeholder
    df = pd.DataFrame(columns=['date', 'start_time', 'end_time', 'duration_hours', 'note'])
    return df
