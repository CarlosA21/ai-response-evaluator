"""FastAPI application — AI Response Evaluator."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.models import EvaluationRequest, EvaluationResult
from app.evaluator import simulate_response, evaluate_response

app = FastAPI(
    title="AI Response Evaluator",
    description=(
        "A lightweight API to evaluate the quality of AI-generated responses "
        "based on correctness, consistency, and robustness."
    ),
    version="1.0.0",
)

# -- CORS (allow any origin for local dev) ------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -- Routes -------------------------------------------------------------------

@app.get("/", tags=["Health"])
async def health_check():
    """Simple health-check endpoint."""
    return {"status": "ok", "service": "ai-response-evaluator"}


@app.post("/evaluate", response_model=EvaluationResult, tags=["Evaluation"])
async def evaluate(request: EvaluationRequest):
    """Evaluate an AI response against expected keywords.

    The response can come from three sources (in priority order):
    1. **simulated_response** — a custom string you provide directly.
    2. **use_openai=true** — calls OpenAI (requires ``OPENAI_API_KEY``).
    3. Otherwise the built-in simulator generates a mock response.
    """
    source = "simulator"

    # 1. Custom response provided by the caller
    if request.simulated_response is not None:
        response_text = request.simulated_response
        source = "custom"

    # 2. OpenAI mode
    elif request.use_openai:
        try:
            from app.openai_client import get_openai_response

            result = get_openai_response(request.prompt)
            if result is None:
                raise RuntimeError("OpenAI returned an empty response.")
            response_text = result
            source = "openai"
        except RuntimeError as exc:
            raise HTTPException(status_code=503, detail=str(exc))

    # 3. Built-in simulator (default)
    else:
        response_text = simulate_response(request.prompt)

    # Score the response
    eval_result = evaluate_response(response_text, request.expected_keywords)

    return EvaluationResult(
        prompt=request.prompt,
        simulated_response=response_text,
        score=eval_result["score"],
        matched_keywords=eval_result["matched_keywords"],
        missing_keywords=eval_result["missing_keywords"],
        evaluation=eval_result["evaluation"],
        source=source,
    )
