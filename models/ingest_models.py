from dataclasses import dataclass
from typing import List, Any, Optional


@dataclass
class TableCell:
    text: str
    x0: float
    y0: float
    x1: float
    y1: float


@dataclass
class PageExtraction:
    page_number: int
    tables: List[Any]
    raw_text_blocks: List[str]


@dataclass
class ExtractionResult:
    file_name: str
    pages: List[PageExtraction]
    meta: Optional[dict] = None
