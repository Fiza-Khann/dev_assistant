"""
Streamlit UI for the AI Dev Assistant.
Run: streamlit run app.py
"""

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="DevCrew",
    page_icon="🤖",
    layout="wide",
)

st.title("DevCrew")
st.caption("Multi-Agent AI Assistant for Software Development · powered by CrewAI")

with st.sidebar:
    st.header("Settings")
    language = st.selectbox("Target Language", ["Python", "JavaScript", "TypeScript", "Java"])
    st.divider()
    st.markdown("**Agents in this crew:**")
    st.markdown("1. Requirements Analyst")
    st.markdown("2. Code Generator")
    st.markdown("3. Code Reviewer")
    st.markdown("4. Test Writer")
    st.markdown("5. Documentation Writer")

user_request = st.text_area(
    "Describe what you want to build",
    placeholder="e.g. Build a REST API endpoint for user authentication with JWT tokens using FastAPI",
    height=120,
)

if st.button("Run Dev Assistant", type="primary", disabled=not user_request.strip()):
    from main import run_dev_assistant

    with st.spinner("Crew is working... this takes 2-5 minutes"):
        try:
            result = run_dev_assistant(user_request, language)

            st.success("Done! All agents completed.")

            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "Spec", "Code", "Review", "Tests", "README"
            ])

            from pathlib import Path
            output = Path("output")

            with tab1:
                st.markdown(output.joinpath("spec.md").read_text() if output.joinpath("spec.md").exists() else "No output")
            with tab2:
                code = output.joinpath("generated_code.py").read_text() if output.joinpath("generated_code.py").exists() else ""
                st.code(code, language="python")
            with tab3:
                st.markdown(output.joinpath("review_report.md").read_text() if output.joinpath("review_report.md").exists() else "No output")
            with tab4:
                test_code = output.joinpath("test_suite.py").read_text() if output.joinpath("test_suite.py").exists() else ""
                st.code(test_code, language="python")
            with tab5:
                st.markdown(output.joinpath("README.md").read_text() if output.joinpath("README.md").exists() else "No output")

        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Make sure your OPENAI_API_KEY is set in .env")
