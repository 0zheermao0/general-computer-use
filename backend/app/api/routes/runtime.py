from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.models.persona import ControlMode
from app.orchestrator.state import AgentStage, OrchestratorState
from app.store import (
    get_runtime_state,
    list_personas,
    list_runtime_states,
    set_runtime_control_mode,
)

router = APIRouter()


class RuntimeStateSummary(BaseModel):
    persona_id: str
    stage: AgentStage
    control_mode: ControlMode
    active_session_id: str | None = None


class RuntimeSummary(BaseModel):
    total_personas: int
    active_sessions: int
    pending_handoffs: int
    states: list[RuntimeStateSummary]


class RuntimeControlRequest(BaseModel):
    control_mode: ControlMode


def to_runtime_state_summary(state: OrchestratorState) -> RuntimeStateSummary:
    return RuntimeStateSummary(
        persona_id=state.persona_id,
        stage=state.stage,
        control_mode=state.control_mode,
        active_session_id=state.active_session_id,
    )


@router.get("/summary", summary="Runtime summary")
def get_runtime_summary() -> RuntimeSummary:
    states = [to_runtime_state_summary(state) for state in list_runtime_states()]
    return RuntimeSummary(
        total_personas=len(list_personas()),
        active_sessions=sum(1 for state in states if state.active_session_id is not None),
        pending_handoffs=sum(1 for state in states if state.control_mode == ControlMode.PENDING_HANDOFF),
        states=states,
    )


@router.get("/{persona_id}", summary="Runtime state")
def get_runtime_state_detail(persona_id: str) -> RuntimeStateSummary:
    state = get_runtime_state(persona_id)
    if state is None:
        raise HTTPException(status_code=404, detail="Runtime state not found")
    return to_runtime_state_summary(state)


@router.post("/{persona_id}/control", summary="Update runtime control mode")
def update_runtime_control_mode(persona_id: str, payload: RuntimeControlRequest) -> RuntimeStateSummary:
    state = set_runtime_control_mode(persona_id, payload.control_mode)
    if state is None:
        raise HTTPException(status_code=404, detail="Runtime state not found")
    return to_runtime_state_summary(state)
