from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_missing_persona_returns_404() -> None:
    response = client.get("/api/personas/unknown")

    assert response.status_code == 404
    assert response.json() == {"detail": "Persona not found"}


def test_get_runtime_state_detail() -> None:
    response = client.get("/api/runtime/customer-support")

    assert response.status_code == 200
    assert response.json() == {
        "persona_id": "customer-support",
        "stage": "observe",
        "control_mode": "ai",
        "active_session_id": "session-001",
    }


def test_update_runtime_control_mode_to_human() -> None:
    response = client.post("/api/runtime/customer-support/control", json={"control_mode": "human"})

    assert response.status_code == 200
    assert response.json() == {
        "persona_id": "customer-support",
        "stage": "observe",
        "control_mode": "human",
        "active_session_id": "session-001",
    }


def test_update_runtime_control_mode_to_pending_handoff() -> None:
    response = client.post(
        "/api/runtime/customer-support/control",
        json={"control_mode": "pending_handoff"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "persona_id": "customer-support",
        "stage": "observe",
        "control_mode": "pending_handoff",
        "active_session_id": "session-001",
    }


def test_missing_runtime_state_returns_404() -> None:
    response = client.post("/api/runtime/unknown/control", json={"control_mode": "human"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Runtime state not found"}


def test_update_runtime_control_mode_back_to_ai() -> None:
    response = client.post("/api/runtime/customer-support/control", json={"control_mode": "ai"})

    assert response.status_code == 200
    assert response.json() == {
        "persona_id": "customer-support",
        "stage": "observe",
        "control_mode": "ai",
        "active_session_id": "session-001",
    }
