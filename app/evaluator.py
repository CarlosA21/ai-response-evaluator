"""Core evaluation logic — simulate responses and score them."""

import random
import re


# ---------------------------------------------------------------------------
# Built-in response simulator (no API key needed)
# ---------------------------------------------------------------------------

# Mapping of simple prompt patterns to plausible mock responses.
_RESPONSE_BANK: dict[str, list[str]] = {
    r"2\s*\+\s*2": [
        "The answer is 4.",
        "2 + 2 equals four.",
        "It's 4, obviously!",
        "The result is 4.",
    ],
    r"capital.*(france|paris)": [
        "The capital of France is Paris.",
        "Paris is the capital city of France.",
        "It's Paris.",
    ],
    r"python": [
        "Python is a high-level programming language known for its readability.",
        "Python is a versatile language used for web development, data science, and AI.",
        "Python was created by Guido van Rossum and released in 1991.",
    ],
    r"machine\s*learning|ml|ai": [
        "Machine learning is a subset of artificial intelligence that enables systems to learn from data.",
        "AI and machine learning involve training models on large datasets to make predictions.",
        "Machine learning uses algorithms like neural networks, decision trees, and support vector machines.",
    ],
}

_FALLBACK_RESPONSES: list[str] = [
    "I'm not sure about that.",
    "That's an interesting question. Let me think...",
    "I don't have enough information to answer accurately.",
    "Could you provide more context?",
]


def simulate_response(prompt: str) -> str:
    """Return a mock AI response for *prompt*.

    The function adds slight non-deterministic variation by randomly
    choosing from a bank of plausible answers (or falling back to a
    generic reply when the prompt is unrecognised).
    """
    prompt_lower = prompt.lower().strip()

    for pattern, responses in _RESPONSE_BANK.items():
        if re.search(pattern, prompt_lower):
            return random.choice(responses)

    return random.choice(_FALLBACK_RESPONSES)


# ---------------------------------------------------------------------------
# Evaluation / Scoring
# ---------------------------------------------------------------------------

def evaluate_response(
    response: str,
    expected_keywords: list[str],
) -> dict:
    """Score *response* against *expected_keywords*.

    Returns a dict with:
        score            – float 0-1
        matched_keywords – list of keywords found
        missing_keywords – list of keywords NOT found
        evaluation       – quality label
    """
    if not expected_keywords:
        return {
            "score": 0.0,
            "matched_keywords": [],
            "missing_keywords": [],
            "evaluation": "poor",
        }

    response_lower = response.lower()

    matched: list[str] = []
    missing: list[str] = []

    for kw in expected_keywords:
        if kw.lower() in response_lower:
            matched.append(kw)
        else:
            missing.append(kw)

    score = len(matched) / len(expected_keywords)

    if score >= 0.9:
        evaluation = "excellent"
    elif score >= 0.7:
        evaluation = "good"
    elif score >= 0.4:
        evaluation = "partial"
    else:
        evaluation = "poor"

    return {
        "score": round(score, 2),
        "matched_keywords": matched,
        "missing_keywords": missing,
        "evaluation": evaluation,
    }
