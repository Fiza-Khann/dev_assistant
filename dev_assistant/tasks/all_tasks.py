from crewai import Task
from agents.analyst import requirements_analyst
from agents.generator import code_generator
from agents.reviewer import code_reviewer
from agents.tester import test_writer
from agents.documenter import doc_writer


analyze_requirements_task = Task(
    description="""Be concise. Analyze the user request and produce a brief spec with:
    1. Project Summary
    2. Functional Requirements (numbered)
    3. Input/Output Contract
    4. Edge Cases (3-5)
    5. Acceptance Criteria
    """,
    expected_output=(
        "A concise markdown spec with all 5 sections. Keep it short and testable."
    ),
    agent=requirements_analyst,
)


generate_code_task = Task(
    description="""Be concise. Using the spec, write clean working Python code.
    - Add type hints and docstrings
    - Handle edge cases and errors
    - Include a __main__ block with a usage example
    """,
    expected_output=(
        "A single working Python file with type hints, docstrings, and error handling."
    ),
    agent=code_generator,
    context=[analyze_requirements_task],
)


review_code_task = Task(
    description="""Be concise. Review the generated code and produce a short report with:
    ## Summary
    2-3 sentence assessment.
    ## Issues Found
    - [CRITICAL/WARNING/SUGGESTION] Line X: issue + fix
    ## Verdict
    APPROVED or NEEDS REVISION.
    """,
    expected_output=(
        "A short markdown review report with Summary, Issues, and Verdict."
    ),
    agent=code_reviewer,
    context=[analyze_requirements_task, generate_code_task],
)


write_tests_task = Task(
    description="""Be concise. Write a pytest test suite for the generated code covering:
    - Happy path
    - Edge cases
    - Invalid inputs
    Use descriptive test names and group tests into classes.
    """,
    expected_output=(
        "A pytest file with at least 5 test cases covering key scenarios."
    ),
    agent=test_writer,
    context=[analyze_requirements_task, generate_code_task, review_code_task],
)


write_docs_task = Task(
    description="""Be concise. Write a README.md with:
    - Overview (1 paragraph)
    - Features (bullet list)
    - Installation steps
    - Usage example
    - Known Limitations
    """,
    expected_output=(
        "A concise README.md ready to push to GitHub. No placeholder text."
    ),
    agent=doc_writer,
    context=[analyze_requirements_task, generate_code_task, review_code_task, write_tests_task],
)