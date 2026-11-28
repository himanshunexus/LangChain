# Prompts — Detailed Notes

## What a prompt template is

A prompt template is a reusable instruction with named input slots. This example asks a model to explain a topic using a requested style. Keeping the prompt separate from its values lets an application reuse the same instruction for many topics.

## Code walkthrough

1. load_dotenv() loads provider credentials from the project .env file.
2. ChatPromptTemplate is imported from LangChain Core because prompt composition is provider-independent.
3. ChatPromptTemplate.from_template("Explain {topic} in {style} language.") creates a template. The braces mark variables named topic and style.
4. ChatOpenAI(...) constructs the model adapter. It requires a valid API key when invoked.
5. prompt.format_messages(topic="vectors", style="simple") replaces each named slot and returns a message list.
6. model.invoke(...) sends those formatted messages to the model.
7. reply.content selects the response text; print displays it.

Flow: template + input dictionary -> formatted messages -> model -> response message -> text.

## Prompt-writing guidance

Use clear instructions, label untrusted user or retrieved content, state the desired output format, and provide examples only when they improve consistency. Do not put secrets in prompts. A prompt alone cannot enforce a business rule; validate important constraints in code.

## Ten real-world uses

1. **Customer support:** Reusable “answer using only these help passages” template -> insert ticket and evidence -> model drafts response -> agent reviews.
2. **Translation:** Template specifies source and target languages -> insert text and language pair -> model translates -> validator checks output.
3. **Tone conversion:** Template defines approved tone -> insert draft and audience -> model rewrites -> editor approves.
4. **Meeting summary:** Template asks for decisions, actions, owners, and uncertainty -> insert transcript -> model returns structured sections -> attendees verify.
5. **Product descriptions:** Template lists required facts and prohibited unsupported claims -> insert product data -> model drafts copy -> catalog team approves.
6. **Classification:** Template defines category descriptions -> insert ticket -> model classifies -> application validates allowed label.
7. **Code explanation:** Template requests a beginner explanation and calls out uncertainty -> insert code -> model explains -> developer reviews.
8. **FAQ generation:** Template asks for question-answer pairs from source text -> insert approved documentation -> model suggests FAQs -> content editor selects.
9. **Research synthesis:** Template requires claims to be linked to provided excerpts -> insert paper passages -> model drafts synthesis -> researcher checks sources.
10. **Learning exercise:** Template sets subject, difficulty, and format -> insert lesson topic -> model creates quiz -> teacher checks answer key.

## Common mistakes

- A variable in a template has no matching value, causing formatting to fail.
- A prompt asks for unsupported facts instead of grounding the answer in supplied sources.
- User data is inserted without delimiting it, making instructions and data easy to confuse.
- Output format is requested in prose but never validated by the application.
- A prompt is treated as access control; permissions must be enforced before data reaches the model.

## Glossary

- **Template:** Reusable text with input variables.
- **Slot/placeholder:** Named variable written inside braces.
- **Formatting:** Replacing each placeholder with a supplied value.
- **Message:** A role-associated chat input such as system or user text.
- **Prompt injection:** Untrusted text attempting to override intended instructions.

