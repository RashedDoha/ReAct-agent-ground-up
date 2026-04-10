import subprocess
import sys

from config import load_config

from .web_search import WebSearchClient


def tool(name: str, description: str | None = None):
    def decorator(func):
        def tool_builder(*args, **kwargs):
            result = func(*args, **kwargs)
            return {
                "name": name,
                "description": description or func.__doc__ or "",
                "result": result,
            }

        return tool_builder

    return decorator


@tool("calculate_sum", "Calculates the sum of two numbers")
def calculate_sum(a: float, b: float) -> float:
    """Calculates the sum of two numbers"""
    return a + b


@tool("execute_code", "Executes the given code")
def execute_code(code: str) -> str:
    """Executes the given code"""
    completed = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        return completed.stderr.strip() or "Code execution failed"
    return completed.stdout.strip() or "Code executed successfully"


@tool("search_web", "Searches the internet for the given query")
def search_web(query: str) -> list:
    """Searches the internet for the given query"""
    config = load_config()
    client = WebSearchClient(config.tavily_api_key)
    return client.search(query)
