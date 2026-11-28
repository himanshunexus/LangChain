# Chains — Detailed Notes

## What this chain does

A chain is a connected sequence of steps. This example fills a prompt template, sends the messages to a chat model, converts the model response to plain text, and returns the definition.

## Code walkthrough

1. load_dotenv() loads API credentials from .env.
2. ChatPromptTemplate.from_template(...) creates a prompt with the variable term.
3. ChatOpenAI(...) constructs the chat model wrapper.
4. definition_chain = prompt | model | StrOutputParser() composes prompt, model, and parser.
5. definition_chain.invoke({"term": "chain"}) passes the input dictionary through the sequence. The term key fills the prompt's {term} placeholder.
6. The parser returns a string. definition stores it and print displays it.

Flow: {"term": value} -> formatted chat messages -> model response -> plain text.

## Why chains are useful

A named chain can be reused from a script, API endpoint, or test. It also provides a clear place to add validation, tracing, retries, branching, or retrieval. A simple linear chain should stay simple; use branches or an agent only when the workflow needs them.

## Ten real-world uses

1. **FAQ response:** Question -> retrieve FAQ -> prompt with evidence -> model -> parsed response with source link.
2. **Translation:** Text and target language -> prompt -> translation model -> output parser -> formatting check.
3. **Meeting summary:** Transcript -> summary prompt -> model -> parser -> save summary and action list.
4. **Invoice explanation:** Invoice fields -> prompt explains charges -> model -> parser -> finance app displays explanation.
5. **Product description:** Product facts -> prompt -> model -> parser -> policy checks and editor approval.
6. **Support classification:** Ticket -> classification prompt -> model -> parser -> category validation -> queue assignment.
7. **Document question answering:** Query -> retriever supplies passages -> prompt -> model -> parser -> cited answer.
8. **Code documentation:** Source file -> prompt requests documentation -> model -> parser -> developer review.
9. **Survey theme extraction:** Response -> extraction prompt -> model -> schema parser -> analytics pipeline.
10. **Personalized tutoring:** Learner profile and question -> prompt -> model -> parser -> app presents lesson and quiz.

## Reliability and costs

Each model-backed invocation may incur provider cost and latency. Set timeouts and handle provider failures. Validate returned content before using it in a database, workflow, or external action. For RAG chains, preserve the documents and metadata that support the answer.

## Glossary

- **Chain:** A sequence of connected operations.
- **LCEL composition:** LangChain's way of combining runnable objects, often using the vertical bar.
- **Input mapping:** Dictionary mapping of input names to values.
- **Intermediate result:** Value passed from one chain step to the next.
- **Output parser:** Step that converts a response object to text or structured data.

