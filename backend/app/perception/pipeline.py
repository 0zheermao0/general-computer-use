from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field

from app.perception.ocr import OCRLine, extract_text
from app.perception.omniparser import OmniParserResult, OmniParserWrapper
from app.perception.template import TemplateMatch, match_templates


class PerceptionSignal(StrEnum):
    WINDOW_VISIBLE = "window_visible"
    UNREAD_BADGE = "unread_badge"
    TEXT_CAPTURED = "text_captured"
    TEMPLATE_MATCHED = "template_matched"


class PerceptionSnapshot(BaseModel):
    persona_id: str
    screenshot_path: str
    signals: list[PerceptionSignal] = Field(default_factory=list)
    extracted_text: list[str] = Field(default_factory=list)
    omniparser_elements: int = 0
    template_matches: list[str] = Field(default_factory=list)
    ocr_lines: int = 0


def run_perception(
    persona_id: str,
    screenshot_path: str,
    template_paths: list[str] | None = None,
    badge_keywords: list[str] | None = None,
) -> PerceptionSnapshot:
    """Run the full ensemble perception pipeline on a screenshot.

    Steps:
    1. OmniParser — GUI element grounding
    2. OCR — text extraction
    3. Template matching — stable UI feature detection
    4. Signal fusion — combine results into PerceptionSignal list
    """
    snapshot = PerceptionSnapshot(
        persona_id=persona_id,
        screenshot_path=screenshot_path,
    )

    # 1. OmniParser
    omni_result: OmniParserResult = OmniParserWrapper.get().parse(screenshot_path)
    if omni_result.elements:
        snapshot.omniparser_elements = len(omni_result.elements)
        snapshot.signals.append(PerceptionSignal.WINDOW_VISIBLE)

    # 2. OCR
    ocr_lines: list[OCRLine] = extract_text(screenshot_path)
    snapshot.ocr_lines = len(ocr_lines)
    if ocr_lines:
        snapshot.extracted_text = [line.text for line in ocr_lines]
        snapshot.signals.append(PerceptionSignal.TEXT_CAPTURED)

    # 3. Template matching
    tpl_matches: list[TemplateMatch] = match_templates(
        screenshot_path, template_paths or []
    )
    if tpl_matches:
        snapshot.template_matches = [m.template_name for m in tpl_matches]
        snapshot.signals.append(PerceptionSignal.TEMPLATE_MATCHED)

    # 4. Unread badge heuristic: OmniParser element labelled "badge"/"dot", or
    #    OCR text matching badge keywords, or template named "*badge*"/"*dot*"
    _badge_kw = set(badge_keywords or ["badge", "dot", "unread", "●", "•"])
    _badge_from_omni = any(
        "badge" in el.label.lower() or "dot" in el.label.lower()
        for el in omni_result.elements
    )
    _badge_from_ocr = any(
        any(kw in line.text.lower() for kw in _badge_kw)
        for line in ocr_lines
    )
    _badge_from_tpl = any(
        "badge" in m.template_name.lower() or "dot" in m.template_name.lower()
        for m in tpl_matches
    )
    if _badge_from_omni or _badge_from_ocr or _badge_from_tpl:
        snapshot.signals.append(PerceptionSignal.UNREAD_BADGE)

    return snapshot
