from enum import StrEnum

from pydantic import BaseModel, Field


class UIAssetKind(StrEnum):
    SCREENSHOT = "screenshot"
    TEMPLATE = "template"
    ANNOTATION = "annotation"


class DetectionMode(StrEnum):
    OMNIPARSER = "omniparser"
    OCR = "ocr"
    TEMPLATE = "template"
    ENSEMBLE = "ensemble"


class ControlMode(StrEnum):
    AI = "ai"
    HUMAN = "human"
    PENDING_HANDOFF = "pending_handoff"


class UIRegion(BaseModel):
    name: str
    x: int
    y: int
    width: int
    height: int


class UIAsset(BaseModel):
    id: str
    label: str
    kind: UIAssetKind
    path: str
    regions: list[UIRegion] = Field(default_factory=list)
    version: int = 1


class DetectionRule(BaseModel):
    id: str
    name: str
    mode: DetectionMode
    asset_ids: list[str] = Field(default_factory=list)
    target_region: str | None = None
    unread_signal: str | None = None


class ConversationPolicy(BaseModel):
    id: str
    auto_reply_topics: list[str] = Field(default_factory=list)
    draft_only_topics: list[str] = Field(default_factory=list)


class EscalationPolicy(BaseModel):
    id: str
    handoff_topics: list[str] = Field(default_factory=list)
    notify_sound: bool = True
    require_ack: bool = True


class Persona(BaseModel):
    id: str
    name: str
    description: str | None = None
    control_mode: ControlMode = ControlMode.AI
    assets: list[UIAsset] = Field(default_factory=list)
    detection_rules: list[DetectionRule] = Field(default_factory=list)
    conversation_policy: ConversationPolicy
    escalation_policy: EscalationPolicy
