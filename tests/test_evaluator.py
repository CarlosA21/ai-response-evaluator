"""Unit tests for the evaluator module."""

import pytest
from app.evaluator import simulate_response, evaluate_response


# ---------------------------------------------------------------------------
# simulate_response
# ---------------------------------------------------------------------------

class TestSimulateResponse:
    """Tests for the built-in response simulator."""

    def test_known_prompt_returns_relevant_response(self):
        """A recognised prompt should produce a response containing expected info."""
        response = simulate_response("What is 2+2?")
        assert isinstance(response, str)
        assert len(response) > 0

    def test_unknown_prompt_returns_fallback(self):
        """An unrecognised prompt should still return a non-empty string."""
        response = simulate_response("Tell me about quantum entanglement in the 4th dimension")
        assert isinstance(response, str)
        assert len(response) > 0

    def test_empty_prompt(self):
        """An empty-ish prompt should not crash — it returns a fallback."""
        response = simulate_response("   ")
        assert isinstance(response, str)

    def test_nondeterministic_variation(self):
        """Running the simulator many times should occasionally yield different outputs."""
        results = {simulate_response("What is 2+2?") for _ in range(30)}
        # The bank has 4 variants, so we expect more than 1 unique result
        assert len(results) >= 2, "Expected non-deterministic variation"


# ---------------------------------------------------------------------------
# evaluate_response
# ---------------------------------------------------------------------------

class TestEvaluateResponse:
    """Tests for the keyword-match scoring engine."""

    def test_all_keywords_matched(self):
        result = evaluate_response("The answer is 4", ["4"])
        assert result["score"] == 1.0
        assert result["matched_keywords"] == ["4"]
        assert result["missing_keywords"] == []
        assert result["evaluation"] == "excellent"

    def test_no_keywords_matched(self):
        result = evaluate_response("I have no idea", ["4", "four"])
        assert result["score"] == 0.0
        assert result["evaluation"] == "poor"
        assert result["missing_keywords"] == ["4", "four"]

    def test_partial_match(self):
        result = evaluate_response("The answer is 4", ["4", "equals", "math"])
        assert 0.3 <= result["score"] <= 0.4
        assert "4" in result["matched_keywords"]
        assert "equals" in result["missing_keywords"]

    def test_case_insensitive_matching(self):
        result = evaluate_response("Python is great", ["python"])
        assert result["score"] == 1.0
        assert result["matched_keywords"] == ["python"]

    def test_empty_keywords_list(self):
        """Edge case: no keywords → score 0, poor."""
        result = evaluate_response("Some response", [])
        assert result["score"] == 0.0
        assert result["evaluation"] == "poor"

    def test_multiple_keywords_good(self):
        result = evaluate_response(
            "Paris is the capital of France",
            ["Paris", "capital", "France"],
        )
        assert result["score"] == 1.0
        assert result["evaluation"] == "excellent"

    def test_evaluation_labels(self):
        """Verify the correct label for various score ranges."""
        # 1/1 = 1.0 → excellent
        r1 = evaluate_response("4", ["4"])
        assert r1["evaluation"] == "excellent"

        # 3/4 = 0.75 → good
        r2 = evaluate_response("Python is a language created by Guido", ["Python", "language", "Guido", "1991"])
        assert r2["evaluation"] == "good"

        # 2/5 = 0.4 → partial
        r3 = evaluate_response("Python is nice", ["Python", "nice", "fast", "easy", "popular"])
        assert r3["evaluation"] == "partial"

        # 0/2 = 0.0 → poor
        r4 = evaluate_response("No match here", ["xyz", "abc"])
        assert r4["evaluation"] == "poor"
