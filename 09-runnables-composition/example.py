from langchain_core.runnables import RunnableLambda, RunnableParallel

word_count = RunnableLambda(lambda text: len(text.split()))
uppercase = RunnableLambda(lambda text: text.upper())
analysis = RunnableParallel(words=word_count, shouting=uppercase)

result = analysis.invoke("Runnables compose small steps")
print(result)


# --- Code notes ---
# word_count: A runnable that splits the input into words and counts them.
# uppercase: A runnable that converts the input text to uppercase.
# RunnableParallel: Runs both branches on the same input and returns a dictionary.
# invoke(...): Supplies the shared input text to both branches.
