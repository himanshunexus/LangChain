# Output Parsers — Detailed Notes

## Purpose of the example

The chain in example.py sends a prompt to a chat model and then uses StrOutputParser to turn the returned message into plain text. The parser makes downstream code independent of the provider's message wrapper.

## Code walkthrough

1. load_dotenv() loads environment variables such as OPENAI_API_KEY.
2. ChatPromptTemplate.from_template(...) creates a reusable prompt with a subject slot.
3. ChatOpenAI(...) creates the chat model adapter.
4. StrOutputParser() creates a parser that extracts text from the model message.
5. prompt | model | StrOutputParser() composes the three runnable stages. The vertical bar means “pass the previous result to the next compatible step.”
6. chain.invoke({"subject": "the Moon"}) supplies a dictionary whose key matches the template slot.
7. print displays the final string.

Flow: input dictionary -> prompt messages -> model message -> parser text -> terminal.

## Parser choices

A string parser returns text. A JSON or schema parser can turn text into data, but valid syntax alone does not guarantee correct facts. When the provider supports structured output, prefer provider-supported schema output for strict data needs, then validate again in application code. Handle parse errors explicitly in real services.

## Ten real-world uses

1. **Plain-text response display:** Model message -> string parser -> UI displays only the answer text.
2. **JSON extraction:** Model response -> JSON parser -> application validates keys and values -> create a draft record.
3. **Customer email drafting:** Prompt and ticket -> model -> string parser -> agent edits the draft.
4. **Summarization service:** Long report -> model summary -> parser returns text -> app stores the summary with source ID.
5. **Product category tagging:** Model returns a label -> parser reads it -> code checks it against the approved category list.
6. **Question generation:** Source passage -> model creates questions -> parser separates output -> teacher reviews before use.
7. **Code generation helper:** Model proposes code text -> string parser extracts code -> developer reviews and runs it in a safe environment.
8. **Structured review extraction:** Model returns fields -> schema parser -> validation -> analyst dashboard.
9. **Translation pipeline:** Model translates content -> string parser -> language and formatting checks -> publish.
10. **Citation extraction:** Model identifies source references -> parser returns fields -> application verifies each reference against the source index.

## Limits and failure handling

Parsers handle representation, not truth. A parser cannot make unsupported claims accurate. A production pipeline should define behavior for empty output, malformed output, extra fields, truncation, and provider errors. Log enough metadata to debug while avoiding sensitive prompt contents.

## Glossary

- **Parser:** Converts a model response into a form an application can use.
- **AIMessage:** LangChain message object that may contain content and metadata.
- **StrOutputParser:** Parser that returns plain text content.
- **LCEL:** LangChain Expression Language, used to compose runnables with operators.
- **Parse error:** Failure to convert output into the expected representation.

