"""Service layer for ingestion: maps raw extraction to models and normalizes.
"""
from typing import Dict, Any
from repositories.ingest_repository import extract_pdf_raw
from models.ingest_models import ExtractionResult, PageExtraction


def extract_pdf(file_path: str, settings: Dict = None) -> ExtractionResult:
    raw = extract_pdf_raw(file_path, settings)
    # Minimal mapping: wrap raw dict into ExtractionResult dataclass
    pages = []
    for i, p in enumerate(raw.get('pages', []), start=1):
        pages.append(PageExtraction(page_number=i, tables=p.get('tables', []), raw_text_blocks=p.get('raw_text_blocks', [])))
    return ExtractionResult(file_name=raw.get('file_name', file_path), pages=pages, meta=raw.get('meta', {}))
