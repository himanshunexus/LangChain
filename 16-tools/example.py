from langchain_core.tools import tool


@tool
def word_count(text: str) -> int:
    """Count the words in the provided text."""
    return len(text.split())


result = word_count.invoke({"text": "Tools connect models to actions."})
print(result)


# --- Code notes ---
# @tool: Registers the function below as a LangChain tool.
# word_count(text): Accepts text and returns the number of whitespace-separated words.
# The docstring describes the tool's purpose to developers and the model.
# word_count.invoke(...): Runs the tool with a dictionary input named text.
