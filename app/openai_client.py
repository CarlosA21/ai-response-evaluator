"""Optional OpenAI integration for real AI responses."""

import os
from typing import Optional

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None  # type: ignore[assignment, misc]


def get_openai_response(prompt: str) -> Optional[str]:
    """Send *prompt* to OpenAI and return the response text.

    Returns ``None`` if the ``openai`` package is not installed or the
    ``OPENAI_API_KEY`` environment variable is not set.

    Raises ``RuntimeError`` if the call fails for any other reason.
    """
    api_key = os.getenv("OPENAI_API_KEY")

    if OpenAI is None:
        raise RuntimeError(
            "The 'openai' package is not installed. "
            "Install it with: pip install openai"
        )

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY environment variable is not set. "
            "Set it to use the OpenAI integration."
        )

    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=256,
        temperature=0.7,
    )

    return response.choices[0].message.content
