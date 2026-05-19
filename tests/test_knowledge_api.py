"""Tests for the knowledge base ingest and query API endpoints."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ingest_accepts_text():
    """Ingest endpoint should accept text and return chunks_added >= 1."""
    response = client.post(
        "/api/knowledge/ingest",
        json={"text": "Our store is open Monday through Friday, 9am to 5pm.", "source": "faq"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "chunks_added" in data
    assert data["chunks_added"] >= 1


def test_query_escalates_on_refund():
    """Query containing 'refund' should return requires_handoff=True."""
    # Ensure there is something in the store first
    client.post(
        "/api/knowledge/ingest",
        json={"text": "We offer full refunds within 30 days of purchase.", "source": "policy"},
    )
    response = client.post(
        "/api/knowledge/query",
        json={"query": "I want a refund for my order", "persona_id": "support-agent"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["requires_handoff"] is True
    assert "Escalation" in data["reasoning"]


def test_query_no_escalation_for_shipping_hours():
    """Query about shipping hours should NOT escalate."""
    # Ensure there is something in the store first
    client.post(
        "/api/knowledge/ingest",
        json={"text": "We ship orders Monday through Friday during business hours.", "source": "faq"},
    )
    response = client.post(
        "/api/knowledge/query",
        json={"query": "What are your shipping hours?", "persona_id": "support-agent"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["requires_handoff"] is False
