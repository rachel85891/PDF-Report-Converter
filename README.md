Project scaffold: Attendance Report Variation Generator

Overview
- Modular Python pipeline that: ingest -> detect -> map -> transform -> validate -> render
- Outputs: HTML, PDF, Excel and a JSON changes log

Quick start
1. Create and activate a Python 3.9+ virtualenv
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run an example (replace input path):

```bash
python run_pipeline.py --input examples/sample.pdf --outdir outputs --seed 42 --config config/variation_rules.yaml
```

Structure
- `ingest/` - PDF extraction
- `detect/` - rule-based classifier
- `schema/` - map source to canonical DataFrame
- `transform/` - deterministic variation rules
- `validate/` - invariant checks
- `render/` - export HTML/PDF/XLSX
- `config/` - rules and parameters
- `tests/` - basic smoke tests
- `PROMPTS_EN.md` - staged AI prompts (English)

Next steps
- Put sample PDFs into `examples/` and run `ingest/analyze_samples.py` (not implemented in scaffold)
