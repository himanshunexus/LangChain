# Retrieval-Augmented Generation — Detailed Notes

## What RAG means

Retrieval-augmented generation (RAG) combines a search step with a language-model step. First, the application finds source passages relevant to a question. Then it gives those passages to a model as context so the answer can be grounded in the application's data.

RAG does not train the model on the documents. It retrieves data at request time. This makes it possible to update the searchable collection without retraining a language model.

## Walkthrough of this lesson's simplified code

1. documents is a list of two local strings. No loader, splitter, embedding model, or vector store is used in this simplified concept example.
2. retrieve(question: str) declares a function accepting a question and returning text.
3. The next(...) expression iterates over documents and returns the first passage that contains the fixed word “memory”; if none matches, it returns “No context found.”
4. Important limitation: the function accepts question but does not use its value to choose a result. The search condition is hard-coded to “memory,” so this is only a flow sketch, not a functioning general search system.
5. answer(question, context) combines the question and retrieved context into a formatted string. It does not call an LLM.
6. question stores the sample user question. context stores the selected passage.
7. print(answer(question, context)) displays both the question and the grounding passage.

The code's actual flow is: local list -> hard-coded selection -> formatted text. A real RAG flow uses a retriever and a model.

## Full RAG application flow

1. **Ingest:** Read authorized source documents.
2. **Prepare:** Clean and split them into passages; preserve source metadata and permissions.
3. **Index:** Create embeddings and store vectors, text, and metadata.
4. **Retrieve:** Embed the user's question and find relevant passages.
5. **Filter/rerank:** Enforce access controls, apply exact filters, and optionally rerank results.
6. **Generate:** Give the model the question and selected passages with instructions to stay grounded.
7. **Return:** Show an answer with source citations and a fallback when evidence is insufficient.
8. **Evaluate/update:** Measure retrieval and answer quality; refresh documents as sources change.

## Ten real-world uses

1. **Internal knowledge assistant:** Employee question -> retrieve authorized policies and wiki passages -> generate cited answer -> employee opens sources.
2. **Customer support:** Ticket -> retrieve current troubleshooting articles -> draft response from evidence -> agent approves.
3. **Technical documentation chat:** Developer question -> retrieve version-matched docs -> answer with page/section links -> developer verifies.
4. **Research synthesis:** Research question -> retrieve papers and excerpts -> summarize evidence with citations -> researcher checks originals.
5. **Legal document discovery:** Matter query -> permission-scoped clause retrieval -> summarize relevant language -> lawyer reviews original clauses.
6. **Product support:** Model number and issue -> retrieve matching manual sections -> provide steps and warnings -> customer confirms product.
7. **Financial-report Q&A:** Analyst query -> retrieve relevant report sections -> create an evidence-based explanation -> link source and period.
8. **Meeting assistant:** Question about a decision -> retrieve transcript excerpts with timestamps -> summarize -> user checks recording.
9. **Training tutor:** Learner question -> retrieve approved course passages -> explain at learner's level -> point to lesson material.
10. **Operations runbook assistant:** Alert details -> retrieve runbook and similar incidents -> propose next diagnostic checks -> engineer executes approved steps.

## When RAG is not enough

RAG can retrieve the wrong passage, miss relevant sources, or present a plausible answer unsupported by evidence. Keep access control outside the model, cite sources, handle no-result cases, and test with known questions. For exact calculations or current database values, query the authoritative system directly instead of asking an LLM to infer them.

## Glossary

- **Retrieval:** Finding relevant records or passages.
- **Augmentation:** Adding retrieved context to the model input.
- **Generation:** Model's creation of a response.
- **Grounding:** Tying an answer to supplied evidence.
- **Index:** Searchable representation of source material.
- **Citation:** Link or identifier that lets a reader inspect the supporting source.

