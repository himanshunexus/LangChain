# Retrievers — Detailed Notes

## What the example demonstrates

A retriever accepts a query and returns relevant Document objects. The example creates two Documents, adds them to an in-memory vector store, adapts the store to the retriever interface, and asks for one result.

The example uses FakeEmbeddings. They are appropriate for learning the API, but they do not represent meaning, so the match is not reliable semantic search. Replace them with real embeddings for an application that needs relevance.

## Code walkthrough

1. FakeEmbeddings, Document, and InMemoryVectorStore are imported.
2. documents is a Python list with two Document objects. page_content stores each passage's text.
3. InMemoryVectorStore(FakeEmbeddings(size=8)) creates a temporary index and its test vectorizer.
4. store.add_documents(documents) embeds the passages and adds them to the store.
5. store.as_retriever(search_kwargs={"k": 1}) makes a retriever adapter. search_kwargs passes a setting to the store search; k=1 asks for one match.
6. retriever.invoke("...") submits the query and returns a list of documents.
7. results[0].page_content selects the first result's text and prints it.

Flow: source Documents -> embedding/index -> question -> retriever -> matching Documents.

## Retriever and vector store: what is the difference?

A vector store is one implementation that stores vectors and performs similarity search. A retriever is a common “give me documents for this query” interface. The retriever may use a vector store, keyword search, database filters, an ensemble of search methods, or a custom function. This separation lets an application change retrieval strategy without rewriting the downstream chain.

## Ten real-world uses

1. **Employee policy retrieval:** Question -> permission-aware retriever -> policy passages -> answer with section citations.
2. **Support troubleshooting:** Error description -> retriever searches manuals and known fixes -> agent sees relevant steps.
3. **Semantic FAQ search:** User query -> FAQ retriever -> ranked answers -> show links and offer escalation.
4. **Research search:** Query -> paper retriever -> passages with DOI/page metadata -> researcher verifies evidence.
5. **E-commerce discovery:** Shopper description -> product retriever -> filter stock and price -> display matching products.
6. **Incident resolution:** Alert summary -> retrieve similar incidents and runbooks -> engineer inspects suggested causes.
7. **Code assistant:** Developer question -> code retriever -> matching source files and symbols -> model explains with paths.
8. **Meeting memory:** Question -> transcript retriever -> time-stamped excerpts -> link to meeting moment.
9. **Contract review support:** Clause query -> authorized contract retriever -> matching clauses -> legal reviewer compares them.
10. **Learning material search:** Learner topic -> course retriever -> level-appropriate lessons -> learning app presents resources.

## Improving retrieval quality

Use meaningful embedding models, suitable chunking, filters, metadata, and representative evaluation questions. Search by vector similarity can return semantically close but irrelevant content. Combine exact filters or keyword search where needed, and consider reranking candidates. Always enforce authorization before exposing retrieved text.

## Glossary

- **Retriever:** Interface that returns Documents for a query.
- **Vector store:** Store and search engine for text embeddings.
- **Embedding:** Vector created from text.
- **k:** Requested number of results.
- **search_kwargs:** Dictionary of options passed to the underlying search behavior.
- **Reranker:** Later step that reorders candidate documents with a more targeted relevance score.

