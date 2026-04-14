"""PDF rendering utilities.

Two approaches are possible: HTML->PDF (WeasyPrint) or overlay (ReportLab).
This module exposes a simple wrapper that currently writes a PDF placeholder.
"""
from typing import Any
import pandas as pd
from pathlib import Path


def render_pdf(df: pd.DataFrame, out_path: str, method: str = 'html'):
    """Render PDF. For scaffold this writes a simple PDF via ReportLab when available.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except Exception:
        # reportlab not installed — write a fallback text file with .pdf extension
        Path(out_path).write_text('PDF renderer missing (install reportlab)', encoding='utf-8')
        return

    c = canvas.Canvas(str(out_path), pagesize=A4)
    c.setFont('Helvetica', 12)
    c.drawString(50, 800, 'Attendance Report (scaffold)')
    y = 760
    for col in df.columns:
        c.drawString(50, y, str(col))
        y -= 14
    c.showPage()
    c.save()
