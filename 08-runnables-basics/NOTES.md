# Runnables, Part 1 — Detailed Notes

## What the example demonstrates

A runnable is a component that follows LangChain's common invocation interface. RunnableLambda adapts a normal Python function so it can be composed with prompts, models, parsers, or other runnables.

## Code walkthrough

1. RunnableLambda is imported from LangChain Core.
2. def make_uppercase(text: str) -> str: declares a Python function that accepts and returns text.
3. text.upper() creates an uppercase version of the input string.
4. RunnableLambda(make_uppercase) wraps the function itself. There are no parentheses after make_uppercase because the function is passed as a value rather than called at that point.
5. uppercase.invoke("...") executes the wrapped function with the sample text.
6. print(result) displays the returned string.

Flow: input string -> runnable wrapper -> Python function -> uppercase string.

## Why wrap a function?

Once wrapped, a function can participate in a larger LangChain pipeline and use common operations such as invoke, batch, and asynchronous execution where supported. Use a normal Python function when no LangChain composition is needed; wrapping adds value when the function must fit into a runnable workflow.

## Ten real-world uses

1. **Input normalization:** User text -> runnable trims whitespace and normalizes casing -> search step receives clean input.
2. **PII masking:** Incoming text -> runnable replaces known sensitive patterns -> later model sees a safer version.
3. **Output cleanup:** Model response -> runnable removes unwanted wrappers -> UI receives display-ready text.
4. **Language detection:** Text -> classifier function wrapped as runnable -> downstream branch chooses a language-specific prompt.
5. **Metadata enrichment:** Document -> runnable adds source labels -> indexing stage stores consistent metadata.
6. **Policy precheck:** Request -> deterministic function checks required fields -> model call proceeds only if complete.
7. **Formatting conversion:** Date or identifier -> runnable converts to a standard representation -> API receives normalized value.
8. **Audit logging:** Workflow input/output -> runnable records permitted metadata -> monitoring system tracks execution.
9. **Custom scoring:** Candidate answer -> function computes a deterministic score -> ranking step uses the score.
10. **Application integration:** LangChain input -> wrapper calls an internal service -> response is adapted to the next runnable's expected shape.

## Good practice

Keep wrapped functions focused and predictable. Avoid hidden side effects, long blocking work, or broad exception swallowing. Validate inputs and return values. If the function calls an external service, add a timeout and explicit error handling.

## Glossary

- **Runnable:** Component with a standard LangChain execution interface.
- **RunnableLambda:** Adapter that wraps a Python callable.
- **Callable:** Function or object that can be called.
- **invoke:** Runs one input through a runnable.
- **Composition:** Connecting runnables into a larger sequence.
- **Side effect:** Change outside the returned value, such as writing a file or sending a request.

