def prompt(question: str) -> str:
    return f"Answer briefly: {question}"


def model(prompt_text: str) -> str:
    return f"[model output for] {prompt_text}"


def parser(model_text: str) -> str:
    return model_text.removeprefix("[model output for] ").strip()


result = parser(model(prompt("Name one use for LangChain.")))
print(result)


# --- Code notes ---
# prompt(question): Adds a short instruction before the question.
# model(prompt_text): Stands in for a language model and returns sample output.
# parser(model_text): Removes the sample prefix and trims extra whitespace.
# The nested call runs from the inside out: prompt -> model -> parser.
# print(result): Displays the final text.
