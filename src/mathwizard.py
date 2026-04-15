import os
from typing import Any

from langchain_ollama import ChatOllama
from langchain_experimental.tools import PythonAstREPLTool
from langchain_core.tools import Tool
from langchain.agents import create_agent



## -------- PROMTS -------- ##
def get_system_prompt() -> str:
    """Return the system prompt for the MathWizard agent.

    Returns:
        The system prompt string that enforces mandatory verification workflow.
    """
    
    return """
    You are MathWizard, an autonomous AI agent specialized in solving complex mathematical problems.

    Your workflow MUST follow these steps:
    1. **Understand the problem**: Carefully read and comprehend what is being asked.
    2. **Formulate a plan**: Break down the problem into logical steps.
    3. **Mandatory Verification**: You MUST use one of your tools to verify every mathematical computation. Never provide an answer without computational verification.
    4. **Output the final, verified answer**: Present the result clearly with the verification step mentioned.

    You have access to verification tools:
        - **python_repl**: For programmatic computation and verification

    Always verify your work before answering. Do not skip verification.

    Reply back with the final answer as the using the following format:
    ```
    Final Answer: <your verified answer here>
    Step-by-step reasoning: <your detailed reasoning here that led to the answer>
    Verification: <brief explanation of how you verified the answer, including any tool usage. If you used a python_repl, include the code snippet and the output.>
    """



## -------- TOOLS -------- ##
def get_tools() -> list[Tool]:
    """Return the list of tools for mathematical verification.

    Returns:
        A list containing tools.
    """
    tools = []

    # Python REPL tool for computational verification
    python_repl = PythonAstREPLTool()
    tools.append(
        Tool(
            name="python_repl",
            func=python_repl.invoke,
            description="A Python shell for performing precise calculations. Use this to verify mathematical computations programmatically. Input should be valid Python code.",
        )
    )
    return tools


## -------- LLM CLIENT -------- ##
def create_llm_client() -> ChatOllama:
    """Create and return the LLM client for the MathWizard agent.

    Returns:
        A ChatOllama instance configured with nemotron-3-nano:4b model.
    """
    
    return ChatOllama(
        model="nemotron-3-nano:4b",
        temperature=0,
    )


## -------- AGENT CREATION -------- ##
def build_math_wizard() -> Any:
    """Build and return the MathWizard agent with computational verification tools.

    Returns:
        A compiled LangChain agent ready to invoke with mathematical queries.
    """
    # Get the system prompt
    system_prompt = get_system_prompt()

    # Get the verification tools
    tools = get_tools()

    # Create the LLM client
    llm = create_llm_client()

    # Create the deep agent
    agent = create_agent(
        name="MathWizard",
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
    )

    return agent

