"""Controller for ingestion operations (CLI-friendly).
"""
from typing import Dict, Any
from services.ingest_service import extract_pdf


def run_extract(file_path: str, out_json: str = None, settings: Dict = None):
    result = extract_pdf(file_path, settings)
    if out_json:
        import json
        with open(out_json, 'w', encoding='utf-8') as f:
            json.dump(result.__dict__, f, ensure_ascii=False, indent=2)
    return result
