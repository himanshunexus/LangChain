documents = [
    "The M1 MacBook Air has 8 GB of unified memory.",
    "A vector store searches embedded document chunks.",
]


def retrieve(question: str) -> str:
    return next((text for text in documents if "memory" in text), "No context found.")


def answer(question: str, context: str) -> str:
    return f"Question: {question}\nGrounding context: {context}"


question = "How much memory does the sample laptop have?"
context = retrieve(question)
print(answer(question, context))


# --- Code notes ---
# documents: The local information available to answer from.
# retrieve(question): Selects a sample passage; this simplified demo checks for “memory”.
# answer(question, context): Combines the question with the retrieved context.
# In a real RAG app, replace this placeholder with a model call using the context.
# The flow is retrieve -> provide context -> generate an answer.
