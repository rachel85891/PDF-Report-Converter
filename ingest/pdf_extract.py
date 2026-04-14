"""PDF extraction utilities.

Stubs only: extract_pdf should return a dict with keys:
  - file_name
  - pages: list of pages where each page contains 'tables' (list of tables),
    'raw_text_blocks' and optional 'page_image'
"""
from typing import Dict, Any


def extract_pdf(file_path: str, settings: Dict = None) -> Dict[str, Any]:
    """Extract tables, text blocks and page images from a PDF.

    This is a stub for the real implementation using `pdfplumber`.

    Returns:
        dict: extraction result ready for classifier.
    """
    # Minimal placeholder structure
    return {
        'file_name': file_path,
        'pages': [],
        'meta': {},
    }
