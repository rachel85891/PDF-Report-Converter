"""Repository layer for PDF extraction. Wraps low-level pdfplumber calls.
"""
from typing import Dict, Any
from ingest.pdf_extract import extract_pdf as _extract_pdf_raw


def extract_pdf_raw(file_path: str, settings: Dict = None) -> Dict[str, Any]:
    """Call lower-level extractor and return raw dict.

    This repository function isolates I/O for testing/mocking.
    """
    return _extract_pdf_raw(file_path, settings)
