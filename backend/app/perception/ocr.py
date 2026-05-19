from __future__ import annotations

import types
from dataclasses import dataclass

_pytesseract: types.ModuleType | None = None
_PILImage: types.ModuleType | None = None
_TESSERACT_AVAILABLE = False
try:
    import pytesseract as _pytesseract  # type: ignore[import,no-redef]
    from PIL import Image as _PILImage  # type: ignore[import,no-redef]
    _TESSERACT_AVAILABLE = True
except ImportError:
    pass

_PaddleOCR: type | None = None
_PADDLE_AVAILABLE = False
try:
    from paddleocr import PaddleOCR as _PaddleOCR  # type: ignore[import,no-redef]
    _PADDLE_AVAILABLE = True
except ImportError:
    pass


@dataclass
class OCRLine:
    text: str
    confidence: float
    bbox: tuple[float, float, float, float] | None = None  # normalized x1,y1,x2,y2


def extract_text(image_path: str) -> list[OCRLine]:
    """Extract text lines from *image_path*.

    Tries PaddleOCR first (better accuracy), falls back to Tesseract, then
    returns empty list if neither is available.
    """
    if _PADDLE_AVAILABLE and _PaddleOCR is not None:
        return _paddle_ocr(image_path)
    if _TESSERACT_AVAILABLE and _pytesseract is not None and _PILImage is not None:
        return _tesseract_ocr(image_path)
    return []


def _paddle_ocr(image_path: str) -> list[OCRLine]:
    assert _PaddleOCR is not None
    try:
        ocr = _PaddleOCR(use_angle_cls=True, lang="ch", show_log=False)
        result = ocr.ocr(image_path, cls=True)
        lines: list[OCRLine] = []
        if not result or not result[0]:
            return lines
        for item in result[0]:
            _, (text, conf) = item
            lines.append(OCRLine(text=text, confidence=float(conf)))
        return lines
    except Exception:
        return []


def _tesseract_ocr(image_path: str) -> list[OCRLine]:
    assert _pytesseract is not None
    assert _PILImage is not None
    try:
        img = _PILImage.open(image_path)
        data = _pytesseract.image_to_data(img, output_type=_pytesseract.Output.DICT)
        lines: list[OCRLine] = []
        for i, text in enumerate(data["text"]):
            text = text.strip()
            if not text:
                continue
            conf = float(data["conf"][i])
            if conf < 0:
                continue
            lines.append(OCRLine(text=text, confidence=conf / 100.0))
        return lines
    except Exception:
        return []
