import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.llm_service import get_llm_engine

# Mock to avoid loading 500MB model during tests
class MockLLMEngine:
    def generate(self, prompt, max_new_tokens): return f"Mocked completion for: {prompt}"
    def encode(self, text): return [1, 2, 3]
    def decode(self, tokens): return "mocked text"

@pytest.fixture
def client():
    # Override the heavy dependency
    app.dependency_overrides[get_llm_engine] = lambda: MockLLMEngine()
    
    # Use context manager for startup/shutdown events
    with TestClient(app) as c:
        yield c
        
    # Cleanup
    app.dependency_overrides = {}

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_generate(client):
    payload = {"text": "hello", "max_new_tokens": 10}
    response = client.post("/api/v1/generate", json=payload)
    assert response.status_code == 200
    assert "generated_text" in response.json()