from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
agent = create_agent(model, [add_numbers], system_prompt="Use tools when arithmetic is needed.")
result = agent.invoke({"messages": [{"role": "user", "content": "What is 19 plus 23?"}]})
print(result["messages"][-1].content)


# --- Code notes ---
# @tool: Registers add_numbers so the agent can use it for arithmetic.
# create_agent(...): Connects the model, tool, and system instruction into an agent.
# agent.invoke(...): Starts the agent with a user message; the agent manages tool calls.
# result["messages"][-1].content: Reads the text from the final message.
# This example needs OPENAI_API_KEY in .env and makes API requests.
