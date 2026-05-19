from __future__ import annotations

from dataclasses import dataclass, field

import importlib.util
_DEPS_AVAILABLE = importlib.util.find_spec("torch") is not None


@dataclass
class ParsedElement:
    label: str
    confidence: float
    bbox: tuple[float, float, float, float]  # x1, y1, x2, y2 normalized 0-1
    element_type: str = "icon"  # "icon" | "text"


@dataclass
class OmniParserResult:
    elements: list[ParsedElement] = field(default_factory=list)
    raw_caption: str = ""
    error: str | None = None


class OmniParserWrapper:
    """Thin wrapper around OmniParser icon_detect + icon_caption models.

    On first call the models are loaded from HuggingFace (cached locally).
    Falls back gracefully when torch/transformers are not available.
    """

    _instance: OmniParserWrapper | None = None

    def __init__(self) -> None:
        self._detect_model = None
        self._caption_model = None
        self._loaded = False

    @classmethod
    def get(cls) -> OmniParserWrapper:
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load(self) -> None:
        if self._loaded:
            return
        if not _DEPS_AVAILABLE:
            self._loaded = True
            return
        try:
            from transformers import AutoModelForObjectDetection, AutoProcessor  # type: ignore[import]
            # OmniParser uses microsoft/OmniParser-v2 weights
            model_id = "microsoft/OmniParser-v2"
            self._detect_processor = AutoProcessor.from_pretrained(model_id)
            self._detect_model = AutoModelForObjectDetection.from_pretrained(model_id)
            self._detect_model.eval()  # type: ignore[union-attr]
        except Exception as exc:
            # Model unavailable (no HF token, no internet, etc.) — degrade gracefully
            self._detect_model = None
            self._load_error = str(exc)
        self._loaded = True

    def parse(self, image_path: str) -> OmniParserResult:
        """Run OmniParser on *image_path* and return structured elements."""
        self._load()

        if not _DEPS_AVAILABLE or self._detect_model is None:
            return OmniParserResult(error="OmniParser model unavailable (deps missing or load failed)")

        try:
            from PIL import Image as PILImage  # type: ignore[import]
            import torch  # type: ignore[import]

            image = PILImage.open(image_path).convert("RGB")
            inputs = self._detect_processor(images=image, return_tensors="pt")

            with torch.no_grad():
                outputs = self._detect_model(**inputs)

            # Post-process detections
            target_sizes = torch.as_tensor([image.size[::-1]])  # type: ignore[attr-defined]
            results = self._detect_processor.post_process_object_detection(
                outputs, threshold=0.3, target_sizes=target_sizes
            )[0]

            w, h = image.size
            elements: list[ParsedElement] = []
            for score, label, box in zip(results["scores"], results["labels"], results["boxes"]):
                x1, y1, x2, y2 = box.tolist()
                elements.append(
                    ParsedElement(
                        label=str(self._detect_model.config.id2label.get(label.item(), label.item())),
                        confidence=float(score),
                        bbox=(x1 / w, y1 / h, x2 / w, y2 / h),
                    )
                )

            return OmniParserResult(elements=elements)

        except Exception as exc:
            return OmniParserResult(error=str(exc))
