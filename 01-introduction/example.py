def fake_model(prompt: str) -> str:
    """Stand in for a language model without a network call."""
    return f"A model would answer this prompt: {prompt}"


question = "What is LangChain useful for?"
answer = fake_model(question)
print(answer)


# --- Code notes ---
# fake_model(prompt): Stands in for an AI and returns text without a network call.
# question: The sample question passed into the function.
# answer: Stores the text returned by fake_model.
# print(answer): Displays the result in the terminal.
