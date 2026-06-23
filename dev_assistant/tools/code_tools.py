"""
Custom tools for the dev assistant agents.
CrewAI tools wrap any function the agents can call during their work.
"""

import subprocess
import tempfile
import os
from crewai.tools import tool


@tool("Execute Python Code")
def execute_python(code: str) -> str:
    """
    Executes a Python code snippet in an isolated subprocess.
    Returns stdout, stderr, and exit code.
    Use this to verify code runs without syntax errors.
    """
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(code)
        tmp_path = f.name

    try:
        result = subprocess.run(
            ["python", tmp_path],
            capture_output=True,
            text=True,
            timeout=15,
        )
        output = f"Exit code: {result.returncode}\n"
        if result.stdout:
            output += f"STDOUT:\n{result.stdout}\n"
        if result.stderr:
            output += f"STDERR:\n{result.stderr}\n"
        return output
    except subprocess.TimeoutExpired:
        return "Error: Code execution timed out (15s limit)"
    except Exception as e:
        return f"Error running code: {str(e)}"
    finally:
        os.unlink(tmp_path)


@tool("Run Pylint Analysis")
def run_pylint(code: str) -> str:
    """
    Runs pylint static analysis on Python code.
    Returns lint score, warnings, and error messages.
    Use this to check code quality and catch issues.
    """
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(code)
        tmp_path = f.name

    try:
        result = subprocess.run(
            ["pylint", tmp_path, "--output-format=text", "--score=yes"],
            capture_output=True,
            text=True,
        )
        return result.stdout or result.stderr or "No output from pylint"
    except FileNotFoundError:
        return "pylint not installed. Run: pip install pylint"
    except Exception as e:
        return f"Error running pylint: {str(e)}"
    finally:
        os.unlink(tmp_path)


@tool("Run Pytest Suite")
def run_pytest(test_code: str, source_code: str) -> str:
    """
    Runs a pytest test file against source code.
    Writes both files to temp dir and runs pytest.
    Returns test results with pass/fail counts.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        src_path = os.path.join(tmpdir, "solution.py")
        test_path = os.path.join(tmpdir, "test_solution.py")

        with open(src_path, "w") as f:
            f.write(source_code)
        with open(test_path, "w") as f:
            f.write(test_code)

        try:
            result = subprocess.run(
                ["pytest", test_path, "-v", "--tb=short"],
                capture_output=True,
                text=True,
                cwd=tmpdir,
                timeout=30,
            )
            return result.stdout or result.stderr
        except FileNotFoundError:
            return "pytest not installed. Run: pip install pytest"
        except subprocess.TimeoutExpired:
            return "Error: Tests timed out (30s limit)"
        except Exception as e:
            return f"Error running tests: {str(e)}"


@tool("Write File")
def write_file(filename: str, content: str) -> str:
    """
    Writes content to a file in the output directory.
    Use this to save generated code, tests, or docs.
    """
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    try:
        with open(filepath, "w") as f:
            f.write(content)
        return f"Successfully wrote {len(content)} chars to {filepath}"
    except Exception as e:
        return f"Error writing file: {str(e)}"
