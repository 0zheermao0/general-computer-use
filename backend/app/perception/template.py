from __future__ import annotations

import types
from dataclasses import dataclass
from pathlib import Path

_cv2: types.ModuleType | None = None
_CV2_AVAILABLE = False
try:
    import cv2 as _cv2  # type: ignore[import,no-redef]
    _CV2_AVAILABLE = True
except ImportError:
    pass


@dataclass
class TemplateMatch:
    template_name: str
    confidence: float
    location: tuple[int, int]  # (x, y) top-left pixel in source image


def match_templates(
    screenshot_path: str,
    template_paths: list[str],
    threshold: float = 0.75,
) -> list[TemplateMatch]:
    """Return all templates that match *screenshot_path* above *threshold*.

    Uses normalised cross-correlation (TM_CCOEFF_NORMED). Silently skips
    missing template files and returns an empty list when opencv is unavailable.
    """
    if not _CV2_AVAILABLE or _cv2 is None:
        return []

    assert _cv2 is not None  # narrows type for pyright

    try:
        src = _cv2.imread(screenshot_path, _cv2.IMREAD_COLOR)
        if src is None:
            return []
        src_gray = _cv2.cvtColor(src, _cv2.COLOR_BGR2GRAY)
    except Exception:
        return []

    matches: list[TemplateMatch] = []
    for tpl_path in template_paths:
        path = Path(tpl_path)
        if not path.exists():
            continue
        try:
            tpl = _cv2.imread(str(path), _cv2.IMREAD_COLOR)
            if tpl is None:
                continue
            tpl_gray = _cv2.cvtColor(tpl, _cv2.COLOR_BGR2GRAY)
            result = _cv2.matchTemplate(src_gray, tpl_gray, _cv2.TM_CCOEFF_NORMED)
            _, max_val, _, max_loc = _cv2.minMaxLoc(result)
            if max_val >= threshold:
                matches.append(
                    TemplateMatch(
                        template_name=path.stem,
                        confidence=float(max_val),
                        location=max_loc,
                    )
                )
        except Exception:
            continue

    return matches
