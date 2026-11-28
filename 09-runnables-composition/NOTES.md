# Runnables, Part 2 — Detailed Notes

## What the example demonstrates

RunnableParallel sends the same input to multiple runnable branches at the same time and collects their results in a dictionary. The sample computes a word count and an uppercase copy independently.

## Code walkthrough

1. RunnableLambda wraps ordinary functions; RunnableParallel combines branches.
2. lambda text: len(text.split()) defines a short unnamed function. split() separates text at whitespace; len() counts the resulting pieces.
3. lambda text: text.upper() returns an uppercase copy of the same input.
4. RunnableLambda(...) adapts each lambda to the runnable interface.
5. RunnableParallel(words=word_count, shouting=uppercase) assigns output names to the branches.
6. analysis.invoke(...) passes the same string to each branch.
7. result is a dictionary, conceptually {"words": number, "shouting": uppercase_text}; print displays it.

Flow: one input -> parallel count branch and uppercase branch -> combined dictionary.

## Parallel does not mean sequential

The branches do not receive each other's results. They each receive the original input. If a later step depends on an earlier result, use a sequence. Parallelism can improve latency when independent branches involve slow calls, though actual execution behavior depends on the runnable and services involved.

## Ten real-world uses

1. **Support-ticket enrichment:** Ticket -> parallel sentiment, product, and urgency extraction -> combine fields -> routing rules.
2. **Search result enrichment:** Query -> parallel keyword search and vector search -> merge candidates -> rerank.
3. **Document analysis:** Document -> parallel summary, entities, and key dates -> combine validated outputs -> review dashboard.
4. **Product recommendations:** User request -> parallel availability, price, and semantic match checks -> combine candidates -> display options.
5. **Meeting processing:** Transcript -> parallel decisions, action items, and risks extraction -> assemble meeting report.
6. **Translation quality checks:** Draft translation -> parallel language detection and terminology checks -> combine warnings -> human editor.
7. **Code review:** Diff -> parallel security, style, and correctness analyses -> merge findings -> developer reviews.
8. **Customer profile response:** Query -> parallel CRM lookup and help-center retrieval -> combine permitted context -> model drafts response.
9. **Moderation prechecks:** Content -> parallel spam, safety, and topic checks -> combine scores -> policy engine decides next step.
10. **Research comparison:** Question -> parallel searches over papers, reports, and internal notes -> deduplicate and rank -> show evidence.

## Design checks

Branches should be independent, use the same compatible input shape, and have clearly named outputs. Consider timeouts and partial failure: one failed branch may affect the combined result. Parallelizing model calls can increase total provider cost even when it reduces response time.

## Glossary

- **RunnableParallel:** Runs named runnable branches from a common input.
- **Branch:** One independent processing path.
- **Lambda:** Compact anonymous function syntax in Python.
- **Dictionary:** Key-value data structure used to name branch outputs.
- **Latency:** Time the user waits for an operation.
- **Reranking:** Reordering search candidates using a more detailed relevance check.

