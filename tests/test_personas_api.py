from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_list_personas() -> None:
    response = client.get("/api/personas")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": "customer-support",
            "name": "Customer Support",
            "description": "Monitor support inboxes and draft safe replies.",
            "control_mode": "ai",
            "asset_count": 2,
            "detection_rule_count": 1,
        }
    ]


def test_get_persona_detail() -> None:
    response = client.get("/api/personas/customer-support")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == "customer-support"
    assert body["conversation_policy"]["draft_only_topics"] == ["refund", "pricing"]
    assert body["escalation_policy"]["handoff_topics"] == ["refund", "pricing", "compensation"]


def test_get_runtime_summary() -> None:
    response = client.get("/api/runtime/summary")

    assert response.status_code == 200
    assert response.json() == {
        "total_personas": 1,
        "active_sessions": 1,
        "pending_handoffs": 0,
        "states": [
            {
                "persona_id": "customer-support",
                "stage": "observe",
                "control_mode": "ai",
                "active_session_id": "session-001",
            }
        ],
    }
