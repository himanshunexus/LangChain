from langchain_core.embeddings import FakeEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

embeddings = FakeEmbeddings(size=8)
store = InMemoryVectorStore(embeddings)
store.add_texts(["The M1 is an Apple chip.", "LangChain builds LLM applications."])
matches = store.similarity_search("What is LangChain?", k=1)
print(matches[0].page_content)


# --- Code notes ---
# FakeEmbeddings(size=8): Makes small test vectors; these do not capture real meaning.
# InMemoryVectorStore: Keeps the sample index in memory, so no database is needed.
# add_texts(...): Adds the sample sentences to the index.
# similarity_search(..., k=1): Requests the single closest match for the query.
# matches[0].page_content: Displays the text in that result.
