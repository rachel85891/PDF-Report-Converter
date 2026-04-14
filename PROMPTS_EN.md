
# Staged AI Prompts (English) — Layered Architecture Required

All prompts must instruct the assistant to implement components following a layered architecture for each functional area. The required layers are:

- `models` — define data models and DTOs (dataclasses or Pydantic models).
- `repositories` — low-level I/O, PDF parsing, reading/writing configurations and template assets.
- `services` — business logic: mapping, deterministic variation rules, validation and transformations. Services accept `seed` and `config` and return explainable `changes_log` items.
- `controllers` — orchestration and CLI entrypoints that call services and coordinate rendering.

For each numbered task below produce files across those layers (for example: `repositories/ingest_repository.py`, `models/ingest_models.py`, `services/ingest_service.py`, `controllers/ingest_controller.py`). Keep interfaces small and testable; pass `seed` and `config` through service APIs; ensure deterministic outputs for fixed seeds; and output `changes_log.json` for every variation run.

Factory pattern requirement:

In addition to the layered architecture, implement a Factory-based creation mechanism so controllers obtain instances of repositories, services and renderers through factories. This improves testability and allows swapping implementations per `type_id` or runtime config. For each area add a factory entry point in `factories/` (for example `factories/factory_registry.py`) exposing methods like `get_repository(name)`, `get_service(name)`, `get_renderer(name)`, and `get_classifier(name)`. Factories should accept optional configuration (e.g., method='overlay' or 'htmlpdf') and a `seed` where appropriate. Include examples in prompts demonstrating how the pipeline controller uses the factory to obtain the correct service implementations.

---

1) Analyze sample PDFs
"""
Create layered components to analyze sample PDFs. Files to add:

- `repositories/samples_repository.py` — `list_and_open_samples(folder)` returns PDF paths and basic metadata.
- `services/samples_service.py` — `analyze_samples(folder, out_json)` uses `pdfplumber` to detect tables and bounding boxes, producing `analysis/report.json`.
- `controllers/samples_controller.py` — CLI wrapper to call the service.

The `services` output must be a JSON listing, per file: number of pages, detected tables (columns, row counts), and bounding boxes for each cell (x0,y0,x1,y1). Use `pandas` for structuring results.
"""

2) PDF extractor
"""
Implement extractor with layers:

- `models/ingest_models.py` — dataclasses: `ExtractionResult`, `PageExtraction`, `TableCell`.
- `repositories/ingest_repository.py` — `extract_pdf_raw(file_path, settings)` using `pdfplumber`, returns raw dicts.
- `services/ingest_service.py` — `extract_pdf(file_path, settings)` maps raw dicts into `models.ExtractionResult` and performs lightweight normalization.
- `controllers/ingest_controller.py` — CLI to extract a single PDF and emit JSON output.

Include logging and debug levels; assume PDFs may include Arabic/Hebrew (right-to-left) or Latin text and ensure UTF-8 handling.
"""

3) Classifier
"""
Implement classifier in layers:

- `models/classifier_models.py` — `ClassificationResult` dataclass.
- `repositories/classifier_repository.py` — optional loaders for templates/keyword sets.
- `services/classifier_service.py` — `classify(extraction: ExtractionResult) -> ClassificationResult` using rule-based heuristics (keywords, header names, column counts). Return `explanation` listing fired rules.
- `controllers/classifier_controller.py` — CLI for classification.

Design classifier to be pluggable: future ML model can be swapped in `services` without changing controllers.
"""

4) Schema mapper
"""
Layered design:

- `models/schema_models.py` — canonical row DTO with fields: `date`, `start_time`, `end_time`, `duration_hours`, `note`.
- `repositories/schema_repository.py` — load mapping templates if present.
- `services/schema_service.py` — implement `map_to_schema(extraction, type_id)` returning a `pandas.DataFrame` of canonical columns, using regex-based column matching.
- `controllers/schema_controller.py` — test CLI.
"""

5) Variation rules config
"""
Store deterministic rules in `config/variation_rules.yaml`. Access them through `repositories/config_repository.py` which validates the schema. Services (`services/variation_service.py`) will apply rules by `rule_id` and must include `explainable_rule_id` for each change.
"""

6) Variation engine
"""
Layered implementation:

- `models/variation_models.py` — rule descriptions and `ChangeLogItem` type.
- `repositories/config_repository.py` — YAML loader and schema validator.
- `services/variation_service.py` — `apply_variation(df, type_id, seed, config)` returns `(df_modified, changes_log)`; use deterministic RNG (`random.Random(seed)` or `numpy.random.Generator`).
- `controllers/variation_controller.py` — CLI for running variations on an input dataset.

`changes_log` must be a JSON list of `{field, row_index, old_value, new_value, rule_id, explain}`.
"""

7) Validators
"""
Implement validation in the service layer:

- `services/validation_service.py` — `validate(df)` returns `(is_valid, issues)` and optionally `auto_fix(df, policy)`.
- `controllers/validation_controller.py` — CLI wrapper.

Checks include: `start<end`, `no_negative_hours`, `monthly_sum_consistent`, and `rounding_consistency`.
"""

8) HTML, PDF and Excel renderers
"""
Layered rendering components:

- `models/render_models.py` — rendering metadata DTOs (fonts, locale, layout hints).
- `repositories/template_repository.py` — load Jinja2 templates and static assets.
- `services/render_service.py` — high-level API `render_all(df, metadata, outdir, method='htmlpdf')` that calls lower-level renderers.
- `controllers/render_controller.py` — CLI to produce outputs.

Renderers must produce: `report.html`, `report.pdf`, `report.xlsx`. Provide two PDF modes: HTML->PDF (WeasyPrint) and Overlay (ReportLab) using original PDF pages as background when preserving exact layout is required.
"""

9) Orchestrator CLI
"""
Implement orchestration as a controller:

- `controllers/pipeline_controller.py` — `run_pipeline(input, outdir, seed, config, dry_run)` coordinates extract -> classify -> map -> apply_variation -> validate -> render.
- `run_pipeline.py` — thin CLI that imports `controllers.pipeline_controller.run_pipeline` and calls it.

All controllers should write a `changes_log.json` and `pipeline.log` into `outdir/<basename>/`.
"""

10) Tests
"""
Write pytest tests for each service (`tests/test_*_service.py`) and for controllers (integration smoke tests). Ensure deterministic results by asserting outputs with fixed seeds.
"""

11) README
"""
Ensure README documents the layered architecture, installation (`pip install -r requirements.txt`), example runs, and how to explain the approach in interviews (deterministic seeds, validation, explainability, and layering benefits).
"""
