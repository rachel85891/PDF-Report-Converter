"""Pipeline controller coordinating the layered services.

This controller is a simple orchestrator demonstrating the Repository/Service/Controller pattern.
"""
from typing import Any
from services.ingest_service import extract_pdf
from detect.classifier import classify
from schema.schema_mapper import map_to_schema
from services.variation_service import apply_variation
from services.validation_service import validate
from services.render_service import render_all
import json
from pathlib import Path


def run_pipeline(input_path: str, outdir: str, seed: int, config: str, dry_run: bool = False):
    outdir = Path(outdir) / Path(input_path).stem
    outdir.mkdir(parents=True, exist_ok=True)

    extraction = extract_pdf(input_path)
    classification = classify(extraction.__dict__)
    df = map_to_schema(extraction.__dict__, classification['type_id'])

    df2, changes_log = apply_variation(df, classification['type_id'], seed, config)
    valid, issues = validate(df2)

    with open(outdir / 'changes_log.json', 'w', encoding='utf-8') as f:
        json.dump(changes_log, f, ensure_ascii=False, indent=2)

    if dry_run:
        print('Dry run complete. Logs saved to', outdir)
        return

    render_all(df2, {'type_id': classification['type_id']}, str(outdir))
    print('Pipeline finished. Outputs in', outdir)
