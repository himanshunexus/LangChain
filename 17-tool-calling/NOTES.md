# Tool Calling — Detailed Notes

## What this example demonstrates

Tool calling is a protocol where a model can return a structured request to use a named tool with arguments. The model does not run the Python function by itself. The application receives the request, checks it, executes the function, returns the result to the model, and may then ask the model for a user-facing response.

The current example demonstrates only the first request step: it binds multiply to the model, asks a question, and prints message.tool_calls. It does not execute the tool or return 42.

## Code walkthrough

1. load_dotenv() loads the OpenAI API key from .env.
2. tool imports the decorator; ChatOpenAI imports the provider chat adapter.
3. @tool exposes multiply as a named tool.
4. The function accepts integer arguments a and b and returns a * b. Its docstring describes the operation.
5. ChatOpenAI(...) creates the model wrapper.
6. model.bind_tools([multiply]) tells the model what tool name and inputs it may request.
7. tool_model.invoke(...) sends the question to the model. The model may return text, a tool request, or both, depending on its response.
8. message.tool_calls reads the structured requests and print displays them.

Flow in this sample: user question -> model selects or declines tool -> display request. The code stops there.

## Full tool-calling loop

A complete application loop is:
User request -> model returns tool name and arguments -> application verifies tool is allowed and validates arguments -> application runs the tool -> tool result is sent back as a tool message -> model produces a final response -> application displays it.

Use LangChain's agent orchestration or implement the loop with the model's tool-call protocol. Do not assume the first model response is the final answer.

## Ten real-world uses

1. **Arithmetic support:** Question -> model requests calculator -> app runs calculation -> model explains the result.
2. **Order status:** Authenticated customer asks about order -> model requests read-only lookup -> app checks ownership -> status returned.
3. **Business-data query:** User asks a metric -> model requests a narrow query tool -> app enforces row/column permissions -> results summarized.
4. **Weather planning:** User asks about forecast -> model requests weather tool with location -> app fetches forecast -> model summarizes it.
5. **Calendar scheduling:** User asks for a meeting time -> model requests availability lookup -> app checks calendar permissions -> user approves booking.
6. **Support ticket creation:** User describes a problem -> model requests ticket tool with draft fields -> user confirms -> app creates ticket.
7. **Knowledge retrieval:** Question -> model requests search -> retriever returns permitted source passages -> model answers with citations.
8. **Inventory check:** Shopper asks if an item is available -> model calls inventory tool -> app checks current stock -> user sees availability.
9. **Code-hosting workflow:** Developer asks for issue context -> model requests repository search -> app returns allowed issue details -> model summarizes.
10. **Document conversion:** User requests a conversion -> model calls a constrained conversion tool -> app validates file and output location -> converted file is returned.

## Safety and reliability

A tool call is a request, not authorization. Check who the user is, whether they may access the requested resource, whether arguments are valid, and whether an action needs confirmation. Use allowlisted tools, input validation, timeouts, and audit records. Be cautious about prompt injection in retrieved webpages or documents that try to persuade the model to call unrelated tools.

## Glossary

- **Tool call:** Structured request naming a tool and its arguments.
- **bind_tools:** Makes tool definitions available to a model.
- **Tool execution:** Application invokes the requested function after validation.
- **Tool result:** Output returned by the function to the orchestration flow.
- **Human-in-the-loop:** Person reviews or confirms an action before it is completed.
- **Idempotent action:** Repeating the same request does not create unintended duplicate effects.

