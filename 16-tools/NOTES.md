# Tools — Detailed Notes

## What a LangChain tool is

A tool is a Python function exposed with a name, description, and input schema. A model may be given information about available tools and request one when useful. In this example the word_count tool counts words locally; it does not need an LLM or an API key.

## Code walkthrough

1. from langchain_core.tools import tool imports LangChain's tool decorator.
2. @tool decorates the function below and creates a LangChain tool from its name, type hints, and docstring.
3. def word_count(text: str) -> int declares a function with text input and integer output.
4. The docstring “Count the words...” explains the tool's purpose. Descriptions matter because a model uses them to decide when a tool is relevant.
5. len(text.split()) separates the text on whitespace and counts the pieces.
6. word_count.invoke({"text": ...}) executes the tool with an input dictionary. The key text must match the function parameter.
7. print(result) displays the integer returned by the tool.

Flow: input dictionary -> tool schema validation -> Python function -> integer result.

## Tools versus models

A tool performs an action or retrieves data using code. A model chooses or requests a tool but does not itself execute the Python function. Tool definitions should be narrow, documented, and safe. A tool that sends email, changes money, or deletes records needs identity checks, authorization, confirmation, and audit logging outside the model.

## Ten real-world uses

1. **Calculator:** Natural-language arithmetic request -> model selects calculator tool -> code calculates -> result returned for explanation.
2. **Order lookup:** Customer and order ID -> identity check -> read-only order tool -> status returned -> model explains status.
3. **Weather lookup:** Location -> weather API tool -> structured forecast -> model summarizes conditions.
4. **Currency conversion:** Amount and currencies -> exchange-rate service -> calculate converted amount -> show rate/time used.
5. **Inventory lookup:** Product ID -> inventory tool checks stock -> model reports availability -> user can continue purchase.
6. **Document search:** Question -> search tool queries authorized index -> return passages and source IDs -> model answers from evidence.
7. **Ticket creation:** User approves issue summary -> ticket tool validates fields -> create a draft or ticket -> return ticket ID.
8. **Calendar availability:** Authenticated user request -> calendar tool checks permitted calendars -> return open slots -> user confirms booking.
9. **Code repository query:** Developer question -> repository tool searches authorized files -> return snippets/paths -> model explains likely behavior.
10. **Form validation:** Submitted fields -> deterministic validation tool checks required rules -> errors returned -> app asks user to correct them.

## Tool design checklist

Give each tool one clear job. Use explicit argument types and descriptions. Validate arguments and caller permissions inside the application. Prefer read-only tools for initial prototypes. Set timeouts on network tools, avoid returning unnecessary sensitive data, and make actions idempotent where possible. Never treat model-selected arguments as trusted.

## Glossary

- **Tool:** Callable function available to an agent or model workflow.
- **Decorator:** Python syntax that wraps or registers a function.
- **Schema:** Description of accepted inputs and expected output shape.
- **Docstring:** Triple-quoted description attached to a function.
- **invoke:** Calls a LangChain tool using its structured input.
- **Authorization:** Application check that decides whether a caller may perform an action.

