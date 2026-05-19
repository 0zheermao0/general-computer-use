from enum import StrEnum

from pydantic import BaseModel

from app.models.persona import ControlMode


class AgentStage(StrEnum):
    IDLE = "idle"
    OBSERVE = "observe"
    DETECT = "detect"
    READ_CONTEXT = "read_context"
    DRAFT_REPLY = "draft_reply"
    NEED_HUMAN = "need_human"
    EXECUTE = "execute"
    VERIFY = "verify"


class OrchestratorState(BaseModel):
    persona_id: str
    stage: AgentStage = AgentStage.IDLE
    control_mode: ControlMode = ControlMode.AI
    active_session_id: str | None = None
