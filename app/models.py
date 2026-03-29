"""Pydantic models for request/response validation."""

from pydantic import BaseModel, Field
from typing import Optional


class EvaluationRequest(BaseModel):
    """Request body for the /evaluate endpoint."""

    prompt: str = Field(
        ...,
        min_length=1,
        description="The prompt to evaluate (e.g. a question sent to an AI).",
        examples=["What is 2+2?"],
    )
    expected_keywords: list[str] = Field(
        ...,
        min_length=1,
        description="Keywords expected in a correct response.",
        examples=[["4", "four"]],
    )
    simulated_response: Optional[str] = Field(
        default=None,
        description=(
            "Optional custom response to evaluate instead of the built-in simulator. "
            "Useful for testing with real AI outputs."
        ),
    )
    use_openai: bool = Field(
        default=False,
        description="If True, query OpenAI for the response instead of using the simulator. Requires OPENAI_API_KEY env var.",
    )


class EvaluationResult(BaseModel):
    """Response body returned by the /evaluate endpoint."""

    prompt: str
    simulated_response: str
    score: float = Field(
        ..., ge=0.0, le=1.0, description="Score from 0.0 to 1.0"
    )
    matched_keywords: list[str]
    missing_keywords: list[str]
    evaluation: str = Field(
        ...,
        description="Quality label: excellent, good, partial, or poor.",
    )
    source: str = Field(
        ...,
        description="Where the response came from: simulator, openai, or custom.",
    )
