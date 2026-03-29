# 🤖 AI Response Evaluator API

A lightweight API built with **FastAPI** to evaluate the quality of AI-generated responses based on correctness, consistency, and robustness.

This project simulates how AI systems (LLMs) can be tested and validated under different inputs, focusing on non-deterministic behavior and response evaluation.

---

## 🚀 Features

- Evaluate AI responses against expected keywords
- Basic scoring system for response quality (0.0 – 1.0)
- Quality labels: **excellent**, **good**, **partial**, **poor**
- Built-in mock response simulator (no API key needed)
- **Optional OpenAI integration** for real AI responses
- Handles edge cases (empty input, invalid prompts, noise)
- Designed for testing non-deterministic systems
- Simple and extensible architecture

---

## 🧠 Use Cases

- Testing chatbot or LLM responses
- Validating correctness of AI outputs
- Evaluating consistency across prompt variations
- Simulating AI QA / evaluation workflows

---

## ⚙️ Tech Stack

- **Python 3.10+**
- **FastAPI** — web framework
- **Pydantic** — data validation
- **Pytest** — testing
- **OpenAI** *(optional)* — real AI responses

---

## 📦 Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd ai-response-evaluator

# Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`  
Interactive docs at `http://127.0.0.1:8000/docs`

---

## 📌 API Endpoints

### `GET /`
Health check — returns `{"status": "ok"}`.

### `POST /evaluate`

Evaluate an AI response against expected keywords.

#### Request Body

```json
{
  "prompt": "What is 2+2?",
  "expected_keywords": ["4"]
}
```

#### Response

```json
{
  "prompt": "What is 2+2?",
  "simulated_response": "The answer is 4.",
  "score": 1.0,
  "matched_keywords": ["4"],
  "missing_keywords": [],
  "evaluation": "excellent",
  "source": "simulator"
}
```

#### Optional Fields

| Field                | Type   | Description                                                  |
| -------------------- | ------ | ------------------------------------------------------------ |
| `simulated_response` | string | Provide your own response to evaluate (bypasses simulator)   |
| `use_openai`         | bool   | Set `true` to call OpenAI instead of the simulator           |

#### Using OpenAI (Optional)

```bash
# Set your API key
export OPENAI_API_KEY="sk-..."   # On Windows: set OPENAI_API_KEY=sk-...

# Install the openai package
pip install openai
```

```json
{
  "prompt": "What is the capital of France?",
  "expected_keywords": ["Paris"],
  "use_openai": true
}
```

---

## 🧪 Run Tests

```bash
pytest tests/ -v
```

---

## 📂 Project Structure

```
ai-response-evaluator/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI application
│   ├── models.py           # Pydantic request/response models
│   ├── evaluator.py        # Response simulator + scoring engine
│   └── openai_client.py    # Optional OpenAI integration
├── tests/
│   ├── __init__.py
│   ├── test_evaluator.py   # Unit tests for evaluator logic
│   └── test_api.py         # Integration tests for API endpoints
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📄 License

MIT
