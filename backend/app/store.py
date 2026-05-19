from app.models.persona import (
    ControlMode,
    ConversationPolicy,
    DetectionMode,
    DetectionRule,
    EscalationPolicy,
    Persona,
    UIAsset,
    UIAssetKind,
    UIRegion,
)
from app.orchestrator.state import AgentStage, OrchestratorState


PERSONAS: list[Persona] = [
    Persona(
        id="customer-support",
        name="Customer Support",
        description="Monitor support inboxes and draft safe replies.",
        control_mode=ControlMode.AI,
        assets=[
            UIAsset(
                id="taskbar-icon",
                label="Taskbar Icon",
                kind=UIAssetKind.SCREENSHOT,
                path="assets/personas/customer-support/taskbar-icon.png",
                regions=[UIRegion(name="badge", x=140, y=8, width=18, height=18)],
            ),
            UIAsset(
                id="chat-window",
                label="Main Chat Window",
                kind=UIAssetKind.ANNOTATION,
                path="assets/personas/customer-support/chat-window.png",
                regions=[UIRegion(name="latest-message", x=48, y=320, width=640, height=180)],
            ),
        ],
        detection_rules=[
            DetectionRule(
                id="unread-badge",
                name="Unread Badge Ensemble",
                mode=DetectionMode.ENSEMBLE,
                asset_ids=["taskbar-icon", "chat-window"],
                target_region="badge",
                unread_signal="red_dot",
            )
        ],
        conversation_policy=ConversationPolicy(
            id="support-replies",
            auto_reply_topics=["shipping", "product_specs", "hours"],
            draft_only_topics=["refund", "pricing"],
        ),
        escalation_policy=EscalationPolicy(
            id="support-handoff",
            handoff_topics=["refund", "pricing", "compensation"],
            notify_sound=True,
            require_ack=True,
        ),
    )
]

RUNTIME_STATES: list[OrchestratorState] = [
    OrchestratorState(
        persona_id="customer-support",
        stage=AgentStage.OBSERVE,
        control_mode=ControlMode.AI,
        active_session_id="session-001",
    )
]


def list_personas() -> list[Persona]:
    return PERSONAS


def get_persona(persona_id: str) -> Persona | None:
    return next((persona for persona in PERSONAS if persona.id == persona_id), None)


def list_runtime_states() -> list[OrchestratorState]:
    return RUNTIME_STATES


def get_runtime_state(persona_id: str) -> OrchestratorState | None:
    return next((state for state in RUNTIME_STATES if state.persona_id == persona_id), None)


def set_runtime_control_mode(persona_id: str, control_mode: ControlMode) -> OrchestratorState | None:
    state = get_runtime_state(persona_id)
    if state is None:
        return None
    state.control_mode = control_mode
    return state


def set_runtime_stage(persona_id: str, stage: AgentStage) -> OrchestratorState | None:
    state = get_runtime_state(persona_id)
    if state is None:
        return None
    state.stage = stage
    return state
