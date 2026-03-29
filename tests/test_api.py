"""Integration tests for the FastAPI application."""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------

class TestHealthCheck:
    def test_root_returns_ok(self):
        resp = client.get("/")
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "ok"


# ---------------------------------------------------------------------------
# POST /evaluate
# ---------------------------------------------------------------------------

class TestEvaluateEndpoint:
    def test_valid_request(self):
        resp = client.post("/evaluate", json={
            "prompt": "What is 2+2?",
            "expected_keywords": ["4"],
        })
        assert resp.status_code == 200
        data = resp.json()
        assert "score" in data
        assert "matched_keywords" in data
        assert "missing_keywords" in data
        assert "evaluation" in data
        assert data["source"] == "simulator"

    def test_custom_simulated_response(self):
        resp = client.post("/evaluate", json={
            "prompt": "Anything",
            "expected_keywords": ["hello", "world"],
            "simulated_response": "hello world!",
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["score"] == 1.0
        assert data["source"] == "custom"

    def test_missing_prompt_returns_422(self):
        resp = client.post("/evaluate", json={
            "expected_keywords": ["4"],
        })
        assert resp.status_code == 422

    def test_empty_prompt_returns_422(self):
        resp = client.post("/evaluate", json={
            "prompt": "",
            "expected_keywords": ["4"],
        })
        assert resp.status_code == 422

    def test_empty_keywords_returns_422(self):
        resp = client.post("/evaluate", json={
            "prompt": "What is 2+2?",
            "expected_keywords": [],
        })
        assert resp.status_code == 422

    def test_response_contains_all_fields(self):
        resp = client.post("/evaluate", json={
            "prompt": "Tell me about Python",
            "expected_keywords": ["Python"],
        })
        assert resp.status_code == 200
        data = resp.json()
        required_fields = {"prompt", "simulated_response", "score",
                           "matched_keywords", "missing_keywords",
                           "evaluation", "source"}
        assert required_fields.issubset(data.keys())

    def test_openai_without_key_returns_503(self):
        """Requesting OpenAI mode without a key should return 503."""
        resp = client.post("/evaluate", json={
            "prompt": "What is 2+2?",
            "expected_keywords": ["4"],
            "use_openai": True,
        })
        # Should be 503 because OPENAI_API_KEY is not set
        assert resp.status_code == 503
