# ReAcT Agent

![Claude](https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white) ![Pydantic](https://img.shields.io/badge/pydantic-%23E92063.svg?style=for-the-badge&logo=pydantic&logoColor=white)


A small ReAct-style Python agent that uses Anthropic for reasoning and tool
selection, then executes local tools (math, code execution, web search) and
streams a final answer.

## What This Project Does

- Uses a ReAct loop (think -> act -> respond).
- Structures intermediate reasoning with a Pydantic schema.
- Supports tool execution for:
	- Summing numbers
	- Running Python snippets
	- Searching the web via Tavily
- Streams final response text from Anthropic.
- Includes colored console logging and console output helpers.

## Tech Stack

- Python 3.13+
- Anthropic SDK
- Tavily Python SDK
- Pydantic
- colorama + progressbar2
- uv for dependency and environment management

## Repository Layout

```
agent/
	base_agent.py       # Abstract agent contract
	react_agent.py      # ReAct implementation (think/act/execute)
llm/
	base_client.py      # Abstract LLM client
	client.py           # Anthropic client singleton wrapper
tools/
	base_tool.py        # Tool decorator and concrete tools
	web_search.py       # Tavily integration
schemas/
	models.py           # Thought/tool-call schemas (Pydantic)
prompt/
	system_prompt.txt   # Core system prompt template
	summary_prompt.txt  # Summary template
	final_prompt.txt    # Final-answer synthesis template
	tool_prompt.py      # Tool definitions injected into system prompt
logger/
	log.py              # Singleton logger setup
utils/
	console.py          # Styled terminal output helpers
	read_prompt.py      # Prompt template loaders
config.py             # Env-driven configuration loading
main.py               # Entry point
```

## Prerequisites

- Python 3.13.11 or newer
- uv installed: https://docs.astral.sh/uv/
- API keys:
	- Anthropic API key
	- Tavily API key

## Setup

1. Clone the repository.
2. Create a `.env` file in the project root.
3. Add required environment variables:

```env
ANTHROPIC_API_KEY=your_anthropic_key
TAVILY_API_KEY=your_tavily_key

# Optional overrides
MODEL_NAME=claude-sonnet-4-6
MAX_TOKENS=1024
TEMPERATURE=0.7
MAX_HISTORY=10
```

4. Install dependencies:

```bash
uv sync
```

## Run

```bash
uv run main.py
```

The current `main.py` includes a hardcoded sample question. Update that string
to test different queries.

## Agent Flow

1. `main.py` initializes logger + `ReactAgent` and sends a question.
2. `ReactAgent.think()` asks Anthropic to produce a structured `Thought`
	 object.
3. The `Thought` specifies a tool name + arguments.
4. `ReactAgent.act()` dispatches the selected tool.
5. Tool results are collected and passed into `final_prompt.txt`.
6. A final streamed answer is generated and printed.

## Built-in Tools

- `calculate_sum(a: float, b: float) -> float`
- `execute_code(code: str) -> str`
- `search_web(query: str) -> list`

Tool metadata is defined in `prompt/tool_prompt.py` and injected into the
system prompt at runtime.

## Logging

- The project uses a singleton logger with a custom color formatter.
- Logger propagation is disabled to avoid duplicate console log lines.

## Linting and Formatting

Run pylint with repository config:

```bash
uv run pylint --rcfile=.pylintrc $(find . -name '*.py' -not -path './.venv/*')
```

Format code:

```bash
uv run black --line-length 80 .
uv run isort .
uv run autopep8 --in-place --recursive --max-line-length 80 .
```

## Notes and Limitations

- `execute_code` runs Python from tool input, so treat it as trusted-only.
- The question is currently hardcoded in `main.py` (no CLI argument parsing
	yet).
- Prompt behavior and output format are driven by files in `prompt/`.

## Future Improvements

- Add CLI input support for interactive prompts.
- Add tests for tool execution and schema validation.
- Add retries/guardrails for malformed tool calls.
- Add persistent memory store for longer conversations.
