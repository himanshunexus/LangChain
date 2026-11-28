from pathlib import Path

from langchain_community.document_loaders import TextLoader

source = Path(__file__).with_name("lesson_data.txt")
documents = TextLoader(str(source), encoding="utf-8").load()
print(f"Loaded {len(documents)} document(s).")
print(documents[0].page_content)


# --- Code notes ---
# Path(__file__).with_name(...): Finds lesson_data.txt beside this script.
# TextLoader(...).load(): Reads the text file into LangChain Document objects.
# encoding="utf-8": Tells the loader how to decode the file's text.
# documents[0].page_content: Selects the first document and reads its text.
