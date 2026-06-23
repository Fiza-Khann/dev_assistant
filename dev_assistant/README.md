# DevCrew
> Multi-Agent AI Assistant for Software Development · Converts a natural language request into production-ready code, tests, and documentation — autonomously.

## Architecture

```
User Request
     ↓
[Agent 1] Requirements Analyst  →  spec.md
     ↓
[Agent 2] Code Generator        →  generated_code.py  (runs & verifies)
     ↓
[Agent 3] Code Reviewer         →  review_report.md   (pylint + manual)
     ↓
[Agent 4] Test Writer           →  test_suite.py      (runs pytest)
     ↓
[Agent 5] Documentation Writer  →  README.md
```

## Setup

```bash
# 1. Clone / copy this project
cd dev_assistant

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your API key
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# 4a. Run via terminal
python main.py

# 4b. Run via Streamlit UI
streamlit run app.py
```

## Usage (terminal)

```python
from main import run_dev_assistant

run_dev_assistant(
    user_request="Build a JWT authentication system with login and token refresh endpoints using FastAPI",
    language="Python"
)
# Outputs saved to /output/
```

## Output Files

| File | Agent | Contents |
|------|-------|----------|
| `output/spec.md` | Analyst | Structured requirements spec |
| `output/generated_code.py` | Generator | Working source code |
| `output/review_report.md` | Reviewer | Bugs, security issues, pylint score |
| `output/test_suite.py` | Tester | pytest file with results |
| `output/README.md` | Documenter | Project documentation |

## Tech Stack

- **CrewAI** — multi-agent orchestration
- **OpenAI GPT-4o** — LLM backbone
- **pylint** — static code analysis
- **pytest** — test execution
- **Streamlit** — optional web UI

## Cost Estimate

Each run uses ~15,000–30,000 tokens across 5 agents.
- GPT-4o-mini: ~$0.01–0.03 per run
- GPT-4o: ~$0.15–0.30 per run
