from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.models.persona import ControlMode, Persona
from app.store import get_persona, list_personas

router = APIRouter()


class PersonaSummary(BaseModel):
    id: str
    name: str
    description: str | None
    control_mode: ControlMode
    asset_count: int
    detection_rule_count: int


@router.get("", summary="List personas")
def list_persona_summaries() -> list[PersonaSummary]:
    return [
        PersonaSummary(
            id=persona.id,
            name=persona.name,
            description=persona.description,
            control_mode=persona.control_mode,
            asset_count=len(persona.assets),
            detection_rule_count=len(persona.detection_rules),
        )
        for persona in list_personas()
    ]


@router.get("/{persona_id}", summary="Get persona detail")
def get_persona_detail(persona_id: str) -> Persona:
    persona = get_persona(persona_id)
    if persona is None:
        raise HTTPException(status_code=404, detail="Persona not found")
    return persona
