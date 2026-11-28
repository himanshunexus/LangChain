import sys

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from youtube_transcript_api import YouTubeTranscriptApi

load_dotenv()
video_id = sys.argv[1]
transcript = YouTubeTranscriptApi().fetch(video_id)
text = " ".join(snippet.text for snippet in transcript.snippets)
chunks = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100).split_text(text)
documents = [Document(page_content=chunk) for chunk in chunks]
store = InMemoryVectorStore.from_documents(documents, OpenAIEmbeddings())
context = store.similarity_search(sys.argv[2], k=4)
prompt = ChatPromptTemplate.from_template("Use only this context: {context}\nQuestion: {question}")
chain = prompt | ChatOpenAI(model="gpt-4o-mini", temperature=0)
reply = chain.invoke({"context": "\n".join(doc.page_content for doc in context), "question": sys.argv[2]})
print(reply.content)


# --- Code notes ---
# sys.argv[1] and sys.argv[2]: Read the video ID and question from command-line arguments.
# YouTubeTranscriptApi: Fetches transcript text only; it does not download video or audio.
# RecursiveCharacterTextSplitter: Divides the transcript into overlapping chunks.
# OpenAIEmbeddings and InMemoryVectorStore: Embed and index chunks for similarity search.
# ChatPromptTemplate and ChatOpenAI: Send the retrieved context and question to the model.
# Run from the project root with: python 15-youtube-chatbot/example.py VIDEO_ID "Your question"
# This example needs OPENAI_API_KEY in .env and makes API requests.
