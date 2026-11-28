from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
tool_model = model.bind_tools([multiply])
message = tool_model.invoke("What is 6 times 7? Use the multiply tool.")
print(message.tool_calls)


# --- Code notes ---
# @tool: Exposes multiply as a tool the model can request.
# model.bind_tools([multiply]): Makes the model aware of the available tool schema.
# tool_model.invoke(...): Asks the model whether to respond or request a tool call.
# message.tool_calls: Shows any tool request returned by the model.
# This example displays the request; it does not execute the tool or return its result.
