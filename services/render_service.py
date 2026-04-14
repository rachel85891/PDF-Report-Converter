"""Render service wrapper that produces HTML, PDF and Excel outputs.
"""
from typing import Dict, Any
import pandas as pd
from render.html_renderer import render_html
from render.pdf_renderer import render_pdf
from render.excel_renderer import render_excel


def render_all(df: pd.DataFrame, metadata: Dict[str, Any], outdir: str):
    outdir = str(outdir)
    render_html(df, outdir + '/report.html')
    render_pdf(df, outdir + '/report.pdf')
    render_excel(df, outdir + '/report.xlsx')
