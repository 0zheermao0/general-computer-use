from __future__ import annotations

from .policy import KnowledgeAnswerDraft, RetrievalHit

ESCALATION_KEYWORDS: frozenset[str] = frozenset(
    {
        "refund",
        "price",
        "pricing",
        "discount",
        "compensation",
        "negotiate",
        "cheaper",
    }
)


def is_escalation_required(text: str) -> bool:
    """Return True if any escalation keyword appears in *text* (case-insensitive)."""
    lowered = text.lower()
    return any(kw in lowered for kw in ESCALATION_KEYWORDS)


def draft_reply(
    query: str,
    hits: list[RetrievalHit],
    persona_id: str,
) -> KnowledgeAnswerDraft:
    """Compose a draft reply from retrieved hits, or escalate when required."""
    if is_escalation_required(query):
        return KnowledgeAnswerDraft(
            question=query,
            answer="",
            citations=[],
            requires_handoff=True,
            reasoning="Escalation keyword detected",
        )

    if hits:
        answer_parts = [f"[{h.source_id}]: {h.snippet}" for h in hits[:3]]
        answer = "\n\n".join(answer_parts)
        citations = hits[:3]
    else:
        answer = "No relevant information found in the knowledge base."
        citations = []

    return KnowledgeAnswerDraft(
        question=query,
        answer=answer,
        citations=citations,
        requires_handoff=False,
        reasoning="",
    )
