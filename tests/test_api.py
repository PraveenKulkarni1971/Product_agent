from fastapi.testclient import TestClient
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from app import nodes
from app.main import app


def test_pipeline_with_fake_llm(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test")
    monkeypatch.setenv("LANGSMITH_TRACING", "false")
    fake = FakeListChatModel(responses=["text"])
    monkeypatch.setattr(nodes, "get_llm", lambda: fake)
    monkeypatch.setattr(nodes.random, "randint", lambda a, b: 3)  # force the loop
    with TestClient(app) as client:
        r = client.post("/api/v1/descriptions", json={"product_name": "Bottle"})
    assert r.status_code == 200
    assert r.json()["improvements"] == 3
