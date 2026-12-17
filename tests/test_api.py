from fastapi.testclient import TestClient

from agent_shovel.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_opportunities():
    response = client.get("/opportunities")
    assert response.status_code == 200
    assert len(response.json()) >= 1
    assert all(item["is_demo"] for item in response.json())


def test_filter_opportunities():
    response = client.get("/opportunities", params={"kind": "bounty", "ai_allowed": "true"})
    assert response.status_code == 200
    assert all(item["kind"] == "bounty" and item["ai_allowed"] is True for item in response.json())


def test_verify_demo_opportunity():
    response = client.get("/opportunities/demo-bounty-001/verify")
    assert response.status_code == 200
    data = response.json()
    assert data["is_demo"] is True
    assert data["verification_status"] == "unknown"
    assert "not a live" in data["warning"]


def test_profitability():
    response = client.post(
        "/profitability",
        json={
            "reward": 100,
            "success_probability": 0.6,
            "total_cost": 15,
            "currency": "USD",
        },
    )
    assert response.status_code == 200
    assert response.json()["expected_net"] == 45
