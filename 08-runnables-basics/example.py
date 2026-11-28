from langchain_core.runnables import RunnableLambda


def make_uppercase(text: str) -> str:
    return text.upper()


uppercase = RunnableLambda(make_uppercase)
result = uppercase.invoke("runnables pass values between steps")
print(result)


# --- Code notes ---
# make_uppercase(text): A regular Python function that changes text to uppercase.
# RunnableLambda: Wraps that function so LangChain can use it as a runnable step.
# uppercase.invoke(...): Runs the wrapped function with the supplied text.
# print(result): Displays the transformed text.
