def test_health(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_triage_endpoint(client, ssi_break):
    resp = client.post("/api/breaks/triage", json=ssi_break.model_dump())
    assert resp.status_code == 200
    body = resp.json()
    assert body["break_id"] == "BRK-001"
    assert body["break_type"] == "ssi_mismatch"
    assert body["requires_approval"] is True


def test_triage_rejects_invalid_payload(client):
    resp = client.post("/api/breaks/triage", json={"break_id": "x"})
    assert resp.status_code == 422
