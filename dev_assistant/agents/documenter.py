from crewai import Agent
from llm_config import groq_llm
from tools.code_tools import write_file

doc_writer = Agent(
    role="Technical Documentation Writer",
    goal=(
        "Produce a complete, developer-friendly README and ensure all functions "
        "have proper docstrings. Output must be ready to push to GitHub."
    ),
    backstory=(
        "You are a technical writer who believes documentation is part of the product. "
        "You write READMEs that other developers actually want to read — clear setup "
        "instructions, real usage examples, API reference tables, and honest notes on "
        "limitations. You also review and complete any missing inline docstrings in the code."
    ),
    llm=groq_llm,
    tools=[write_file],
    verbose=True,
    allow_delegation=False,
)
