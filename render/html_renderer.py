"""Render attendance DataFrame to HTML using Jinja2 templates.
"""
from typing import Any
import pandas as pd
from jinja2 import Environment, FileSystemLoader
from pathlib import Path


def render_html(df: pd.DataFrame, out_path: str):
    """Render `df` into an HTML file at `out_path`.

    This stub uses a simple inline template if no templates directory is present.
    """
    env = Environment(loader=FileSystemLoader('.'))
    template_str = """
    <html><head><meta charset='utf-8'><title>Report</title></head>
    <body>
    <h1>Attendance Report</h1>
    <table border='1'>
    <thead><tr>{% for c in columns %}<th>{{c}}</th>{% endfor %}</tr></thead>
    <tbody>
    {% for row in rows %}<tr>{% for cell in row %}<td>{{cell}}</td>{% endfor %}</tr>{% endfor %}
    </tbody></table></body></html>
    """
    tmpl = env.from_string(template_str)
    html = tmpl.render(columns=list(df.columns), rows=df.fillna('').values.tolist())
    Path(out_path).write_text(html, encoding='utf-8')
