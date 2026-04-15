# AGENT.md - agent-harness-engineering

## Overview
MathWizard is an autonomous AI agent that solves mathematical problems using a local LLM (nemotron-3-nano:4b) with LangChain/deepagents. The agent enforces mandatory verification using computational tools.

## Project Structure
```
.
├── src/
│   └── mathwizard.py       # Agent builder: build_math_wizard()
├── app.py                  # marimo notebook UI
├── pyproject.toml          # Dependencies
├── langgraph.json          # LangGraph config
├── .env                    # Environment variables
├── .python-version         # Python 3.11
└── .agents/skills/         # Custom marimo skills
    ├── marimo-pair/
    ├── marimo-notebook/
    └── anywidget-generator/
```

## Architecture

- **Model**: `nemotron-3-nano:4b` via langchain-ollama
- **Temperature**: 0 (deterministic)
- **Observability**: LangSmith tracing enabled

## Running the App
```bash
marimo run app.py
```

## Key Implementation Notes
- Model: `nemotron-3-nano:4b` via ChatOllama (temperature=0)
- Tools: `PythonAstREPLTool` for computational verification
- The agent uses `create_agent` from langchain.agents (not `create_deep_agent` as project.md suggested)
- Python 3.11+ required

## Skills
Custom skills exist in `.agents/skills/` for working with marimo notebooks (marimo-pair, marimo-notebook, anywidget-generator).

## Code Quality
The coding agent must always use **ruff** as the linter and **mypy** as the type checker. After every code writing task, the agent MUST run both tools to verify the code:

```bash
ruff check .
mypy .
```

This is a **mandatory step** and must not be skipped. Any lint errors or type errors must be fixed before considering the task complete.
