from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "LangChain loads documents. Splitters divide long documents. Overlap preserves context."
splitter = RecursiveCharacterTextSplitter(chunk_size=35, chunk_overlap=8)
chunks = splitter.split_text(text)
for number, chunk in enumerate(chunks, start=1):
    print(number, chunk)


# --- Code notes ---
# RecursiveCharacterTextSplitter: Splits long text at sensible boundaries.
# chunk_size=35: Sets the target maximum chunk length in characters.
# chunk_overlap=8: Repeats some characters between neighboring chunks for context.
# enumerate(..., start=1): Numbers chunks starting from one.
