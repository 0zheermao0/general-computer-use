from __future__ import annotations

from pydantic import BaseModel
from fastapi import APIRouter

from app.knowledge.store import KnowledgeStore
from app.knowledge.router import draft_reply
from app.knowledge.policy import KnowledgeAnswerDraft

router = APIRouter()

# Single shared store instance (per-process singleton).
_store = KnowledgeStore()


class IngestRequest(BaseModel):
    text: str
    source: str


class IngestResponse(BaseModel):
    chunks_added: int


class QueryRequest(BaseModel):
    query: str
    persona_id: str
    n_results: int = 3


@router.post("/ingest", summary="Ingest text into the knowledge base")
def ingest(body: IngestRequest) -> IngestResponse:
    chunks_added = _store.ingest(text=body.text, source=body.source)
    return IngestResponse(chunks_added=chunks_added)


@router.post("/query", summary="Query the knowledge base and get a drafted reply")
def query(body: QueryRequest) -> KnowledgeAnswerDraft:
    hits = _store.retrieve(query=body.query, n_results=body.n_results)
    return draft_reply(query=body.query, hits=hits, persona_id=body.persona_id)
