import time
import litellm
from litellm import RateLimitError
from dotenv import load_dotenv

load_dotenv()

# ── Patch 1: strip cache_breakpoint from every message ──────────────────────
def _strip_cache(messages):
    if not isinstance(messages, list):
        return messages
    for m in messages:
        if not isinstance(m, dict):
            continue
        m.pop("cache_breakpoint", None)
        content = m.get("content")
        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict):
                    block.pop("cache_breakpoint", None)
    return messages

_orig = litellm.completion

def _patched(*args, **kwargs):
    if "messages" in kwargs:
        kwargs["messages"] = _strip_cache(kwargs["messages"])
    # Patch 2: retry on rate limit
    for attempt in range(6):
        try:
            return _orig(*args, **kwargs)
        except RateLimitError:
            wait = 40 * (attempt + 1)
            print(f"\n[DevCrew] Rate limit — waiting {wait}s (attempt {attempt+1}/6)...")
            time.sleep(wait)
    raise Exception("Rate limit retries exhausted.")

litellm.completion = _patched
# ────────────────────────────────────────────────────────────────────────────

from crewai import Crew, Process
from agents.analyst import requirements_analyst
from agents.generator import code_generator
from agents.reviewer import code_reviewer
from agents.tester import test_writer
from agents.documenter import doc_writer
from tasks.all_tasks import (
    analyze_requirements_task,
    generate_code_task,
    review_code_task,
    write_tests_task,
    write_docs_task,
)
from pathlib import Path


def run_dev_assistant(user_request: str, language: str = "Python") -> dict:
    print(f"\n{'='*60}")
    print(f"  DevCrew — Multi-Agent AI Assistant for Software Development")
    print(f"{'='*60}")
    print(f"  Request : {user_request}")
    print(f"  Language: {language}")
    print(f"{'='*60}\n")

    analyze_requirements_task.description += f"\n\nUser Request: {user_request}\nTarget Language: {language}"
    generate_code_task.description += f"\nTarget Language: {language}"

    crew = Crew(
        agents=[
            requirements_analyst,
            code_generator,
            code_reviewer,
            test_writer,
            doc_writer,
        ],
        tasks=[
            analyze_requirements_task,
            generate_code_task,
            review_code_task,
            write_tests_task,
            write_docs_task,
        ],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff()

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    (output_dir / "spec.md").write_text(str(analyze_requirements_task.output) if analyze_requirements_task.output else "")
    (output_dir / "generated_code.py").write_text(str(generate_code_task.output) if generate_code_task.output else "")
    (output_dir / "review_report.md").write_text(str(review_code_task.output) if review_code_task.output else "")
    (output_dir / "test_suite.py").write_text(str(write_tests_task.output) if write_tests_task.output else "")
    (output_dir / "README.md").write_text(str(write_docs_task.output) if write_docs_task.output else "")

    print(f"\n{'='*60}")
    print("  All outputs saved to /output/")
    print(f"{'='*60}\n")

    return result


if __name__ == "__main__":
    request = input("Describe what you want to build:\n> ")
    lang = input("Target language (default: Python):\n> ").strip() or "Python"
    run_dev_assistant(request, lang)