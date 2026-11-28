from langchain_core.embeddings import FakeEmbeddings
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore

documents = [
    Document(page_content="A retriever returns documents relevant to a query."),
    Document(page_content="A vector store indexes embeddings for similarity search."),
]
store = InMemoryVectorStore(FakeEmbeddings(size=8))
store.add_documents(documents)
retriever = store.as_retriever(search_kwargs={"k": 1})
results = retriever.invoke("How do I find a matching document?")
print(results[0].page_content)


# --- Code notes ---
# Document: Holds text in its page_content field.
# InMemoryVectorStore: Indexes the sample documents using fake test embeddings.
# as_retriever(...): Adapts the vector store to LangChain's retriever interface.
# search_kwargs={"k": 1}: Asks the retriever to return one matching document.
# retriever.invoke(...): Searches with the question and returns matching documents.
