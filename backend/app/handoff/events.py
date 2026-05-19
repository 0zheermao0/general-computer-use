from enum import StrEnum

from pydantic import BaseModel


class HandoffReason(StrEnum):
    PRICING = "pricing"
    REFUND = "refund"
    PROMISE = "promise"
    MANUAL_OVERRIDE = "manual_override"


class HandoffEvent(BaseModel):
    session_id: str
    reason: HandoffReason
    message: str
    acknowledged: bool = False
