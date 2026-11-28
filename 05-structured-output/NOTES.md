# Structured Output — Detailed Notes

## Purpose of this example

A language model normally returns free-form text. Structured output asks it to return fields that match a schema, so application code can read named values instead of trying to interpret a paragraph.

## Code walkthrough

1. Literal is imported from Python's typing module. It defines a value restricted to a fixed set.
2. BaseModel and Field come from Pydantic. BaseModel defines a validated data model; Field adds descriptions and constraints.
3. load_dotenv() makes the API key in .env available to the OpenAI integration.
4. class Review(BaseModel): declares a schema named Review.
5. sentiment has type Literal["positive", "negative", "neutral"], restricting its result to one of those labels. Field(description=...) tells the model what the field means.
6. summary: str declares a text field. Its description requests a one-sentence summary.
7. ChatOpenAI(...) creates the hosted chat model.
8. model.with_structured_output(Review) configures the model wrapper to request output matching the schema.
9. structured_model.invoke(...) sends the review text and returns a Review-like validated object.
10. result.sentiment and result.summary read the fields; print displays them.

Flow: input text -> model follows schema -> provider response is parsed and validated -> application reads typed fields.

## Why schema validation matters

A schema catches missing or incorrectly typed fields before downstream code uses them. It does not prove the model's judgment is true. For example, a valid sentiment label can still be the wrong sentiment. Keep business decisions, numerical checks, permissions, and high-impact decisions under deterministic rules or human review.

## Ten real-world uses

1. **Review analytics:** Review text -> schema returns sentiment, topics, and summary -> validate fields -> aggregate trends for analysts.
2. **Support ticket routing:** Ticket -> schema returns product area and urgency -> verify allowed values -> route to a team.
3. **Invoice extraction:** OCR text -> schema returns invoice number, dates, and totals -> validate types and arithmetic -> accountant confirms.
4. **Lead intake:** Contact message -> schema returns requested service and follow-up date -> validate against CRM fields -> sales representative reviews.
5. **Meeting action items:** Transcript -> schema returns task, owner, and due date -> check dates and names -> create draft tasks for approval.
6. **Product feedback:** Feedback -> schema returns feature area and issue type -> validate categories -> populate an analytics system.
7. **Document triage:** Document excerpt -> schema returns document type and key dates -> verify fields -> send to the correct workflow.
8. **Compliance review support:** Policy text -> schema returns potential concern and source excerpt -> reviewer investigates; schema output is not a legal conclusion.
9. **Survey analysis:** Free-text response -> schema returns theme and concise summary -> validate allowed theme -> report aggregate patterns.
10. **Content metadata:** Article -> schema returns title suggestions, tags, and reading level -> editor approves before publishing.

## Production checks

Validate numeric totals and dates in application code. Decide what to do when a field is absent or the provider cannot produce the requested schema. Store the source text and traceable identifiers so an operator can audit why a result was created.

## Glossary

- **Schema:** Definition of expected fields and types.
- **Pydantic model:** Python class that validates data against declared fields.
- **Literal:** Type restricted to an exact set of values.
- **Field description:** Human-readable guidance included with field metadata.
- **Validation:** Checking that returned data has the expected shape and types.
- **Structured output:** Model response parsed into named fields rather than a plain paragraph.

