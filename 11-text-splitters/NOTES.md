# Text Splitters — Detailed Notes

## What the example does

The example uses RecursiveCharacterTextSplitter to divide one paragraph into chunks with a target size of 35 characters and an overlap of 8 characters. Splitting makes long material easier to embed, retrieve, display, and fit into a model's context window.

## Code walkthrough

1. RecursiveCharacterTextSplitter is imported from the dedicated text-splitters package.
2. text stores a sample paragraph.
3. RecursiveCharacterTextSplitter(chunk_size=35, chunk_overlap=8) creates a splitter. chunk_size is a target maximum, not a guarantee that every chunk has exactly that length. chunk_overlap repeats part of one chunk in the next.
4. splitter.split_text(text) returns a list of text chunks.
5. for number, chunk in enumerate(chunks, start=1) loops through the chunks and assigns a human-friendly number beginning at one.
6. print(number, chunk) displays each number and its chunk.

Flow: long text -> choose boundaries -> create overlapping chunks -> embed/index or send selected chunks to a model.

## Why overlap and boundaries matter

Overlap preserves nearby context when a sentence falls across a chunk boundary. Too little overlap can separate a definition from its explanation; too much overlap stores repeated text and can waste memory. Recursive splitters try larger semantic boundaries (such as paragraphs) before smaller ones, but chunking should be tested against the actual source format.

## Ten real-world uses

1. **PDF question answering:** Extract pages -> split on headings and paragraphs -> preserve page references -> retrieve chunks for answers.
2. **Policy search:** Handbook -> split by section -> attach policy heading and revision -> search current section and cite it.
3. **Code retrieval:** Source files -> split by functions/classes where possible -> retain file and symbol names -> retrieve code context for developer questions.
4. **Support article indexing:** Help pages -> split by topic and procedure -> store URL and heading -> return concise relevant instructions.
5. **Research literature search:** Papers -> split by section and paragraph -> retain DOI/page/section -> retrieve evidence for a research query.
6. **Transcript recall:** Transcript -> split by speaker turns or time windows -> keep timestamps -> retrieve excerpts with playback locations.
7. **Legal clause search:** Contracts -> split by clauses rather than arbitrary characters -> preserve clause/page IDs -> find related language.
8. **Product manuals:** Manual -> split by procedure and warning -> keep model number and page -> retrieve instructions for a specific product.
9. **Email archive:** Long email threads -> split by message while retaining sender/date -> search relevant decisions and dates.
10. **Large web pages:** HTML -> remove navigation boilerplate -> split by content headings -> index the main article and URL.

## Chunking trade-offs

Very small chunks can lose context and return fragments. Very large chunks may dilute similarity and consume model context. Character counts are not token counts. Keep metadata on each chunk, test retrieval with real queries, and adjust the size and overlap based on evidence rather than selecting a universal value.

## Glossary

- **Chunk:** Smaller passage made from a larger source.
- **chunk_size:** Target upper size of each chunk, measured here in characters.
- **chunk_overlap:** Text repeated between neighboring chunks.
- **Boundary:** Point where one chunk ends and another begins.
- **Context window:** Maximum input/output token capacity a model can process at once.
- **Recursive splitting:** Trying larger separators first, then smaller ones as needed.

