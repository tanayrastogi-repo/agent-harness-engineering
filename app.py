import marimo

__generated_with = "0.23.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Math Wizard
    **MathWizard** is an autonomous, trustworthy AI worker designed to solve complex mathematical problems. The core objective is to build a highly regulated "Agent Harness" around a local Large Language Model (LLM). The agent must formulate a step-by-step plan, strictly verify its mathematical reasoning using computational tools, and provide a verified final answer.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    # Interactive Chat UI for MathWizard

    from src.mathwizard import build_math_wizard

    def create_math_chat():
        """Create an interactive chat UI for the MathWizard agent."""

        def math_model(messages: list, config: dict) -> str:
            """The model function for the chat UI.

            Args:
                messages: List of chat messages (ChatMessage objects)
                config: Configuration dict with temperature, max_tokens, etc.

            Returns:
                The assistant's response as a string.
            """
            # Get the latest user message
            user_message = messages[-1].content if messages else ""

            if not user_message:
                return "Please enter a math question."

            # Build the agent input
            agent_input = {
                "messages": [
                    {"role": msg.role, "content": msg.content} for msg in messages
                ]
            }

            # Invoke the MathWizard agent
            agent = build_math_wizard()
            result = agent.invoke(agent_input)

            # Return the assistant's response
            return result["messages"][-1].content

        # Create and return the chat UI
        return mo.ui.chat(
            model=math_model,
            prompts=[
                "What is the derivative of x^2 + 3x?",
                "Solve: 2x + 5 = 15",
                "What is the integral of x^2?",
            ],
            show_configuration_controls=False,
            config={"temperature": 0, "max_tokens": 4096},
        )

    # Display the chat UI
    math_chat = create_math_chat()
    math_chat
    return (build_math_wizard,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Agent Graph
    """)
    return


@app.cell(hide_code=True)
def _(build_math_wizard, mo):
    mo.mermaid(build_math_wizard().get_graph().draw_mermaid())
    return


@app.cell
def _(build_math_wizard, os):
    def run_harbor_task() -> str:
        """Run the MathWizard agent with HARBOR_TASK_INSTRUCTION environment variable.

        This function is the entrypoint for Harbor framework integration.

        Returns:
            The final answer from the agent.

        Raises:
            ValueError: If HARBOR_TASK_INSTRUCTION environment variable is not set.
        """
        instruction = os.getenv("HARBOR_TASK_INSTRUCTION")
        if not instruction:
            raise ValueError(
                "HARBOR_TASK_INSTRUCTION environment variable not set"
            )

        agent = build_math_wizard()
        result = agent.invoke(
            {"messages": [{"role": "user", "content": instruction}]}
        )
        return str(result["messages"][-1].content)

    return


if __name__ == "__main__":
    app.run()
