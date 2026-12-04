from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_query():
    response = client.post("/query", json={"question": "What is the default retriever?", "top_k": 2})
    assert response.status_code == 200
    body = response.json()
    assert body["mode"] == "extractive"
    assert body["sources"]
    assert "TF-IDF" in body["answer"] or "retriever" in body["answer"].lower()
