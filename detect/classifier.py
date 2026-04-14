"""Rule-based classifier to detect report type.

Provides `classify(extraction)` that returns a dict with `type_id`, `confidence`, `explanation`.
"""
from typing import Dict, Any


def classify(extraction: Dict[str, Any]) -> Dict[str, Any]:
    """Classify an extracted PDF into a report type.

    This is a simple rule-based stub. Real implementation should inspect
    headings, table shapes and keywords.
    """
    # Placeholder: always return type_A with high confidence
    return {
        'type_id': 'type_A',
        'confidence': 0.95,
        'explanation': ['default_rule']
    }
