from pydantic import BaseModel, Field


class RetrievalHit(BaseModel):
    source_id: str
    snippet: str
    score: float


class KnowledgeAnswerDraft(BaseModel):
    question: str
    answer: str
    citations: list[RetrievalHit] = Field(default_factory=list)
    requires_handoff: bool = False
    reasoning: str = ""
