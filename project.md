# MathWizard Agent

## 1. Project Overview
**MathWizard** is an autonomous, trustworthy AI worker designed to solve complex mathematical problems. The core objective is to build a highly regulated "Agent Harness" around a local Large Language Model (LLM). The agent must formulate a step-by-step plan, strictly verify its mathematical reasoning using computational tools, and provide a verified final answer. 

The system will be evaluated using the Harbor framework to ensure the harness effectively steers the model toward accurate solutions.

## 2. Tech Stack
* **Language:** Python 3.10+
* **Agent Framework:** LangChain `deepagents` (`create_deep_agent`)
* **Local LLM Integration:** `langchain-ollama` (Target Model: `nemotron-3-nano:4b`)
* **Tools (Sensors):** * `PythonAstREPLTool` (Sandboxed computational verification)
* **Observability:** LangSmith (for tracing the cybernetic steering loop)
* **Evaluation:** Harbor Framework

## 3. Functional Requirements (FR)

### FR1: Local LLM Configuration
* The system must instantiate a `ChatOllama` client targeting the `nemotron-3-nano:4b` model.
* The model temperature must be set to `0` to ensure deterministic, analytical reasoning.

### FR2: Tooling & Sensors (The Control Harness)
* The agent must be equipped with the `PythonAstREPLTool` for programmatic calculation.
* **TDD Focus:** Write tests that mock these tools to ensure the agent attempts to call them with correct parameters when asked a math question.

### FR3: System Prompt (The Guide)
* The agent must be initialized with a strict system prompt instructing it to:
  1. Understand the problem.
  2. Formulate a plan.
  3. **Mandatory Verification:** Use Python tools to compute the answer. 
  4. Output the final, verified answer.

### FR4: The Deep Agent Harness (Infrastructure)
* Use `create_agent` to wrap the LLM, Tools, and System Prompt.
* Provide a single initialization function (e.g., `build_math_wizard()`) that returns the compiled agent.

### FR5: Harbor Framework Integration
* Create an entrypoint shell script (`run_agent.sh`).
* The script must read the `HARBOR_TASK_INSTRUCTION` environment variable.
* The script must invoke the MathWizard agent with this instruction and output *only* the final content from the agent to `stdout`.

### FR6: Observability
* The code must support LangSmith tracing via standard environment variables (`LANGCHAIN_TRACING_V2`, `LANGCHAIN_API_KEY`, `LANGCHAIN_PROJECT`). No custom tracing code is required, but the agent must be built using standard LangChain primitives to ensure automatic instrumentation.

## 4. Environment Variables Expected
The final application expects the following environment variables to be present in the host system:
* `LANGCHAIN_API_KEY`
* `LANGCHAIN_TRACING_V2`
* `HARBOR_TASK_INSTRUCTION` (Provided by Harbor)