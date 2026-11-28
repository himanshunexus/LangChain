# YouTube Chatbot with RAG — Detailed Notes

## What this example does

The script takes a YouTube video ID and a question from the command line, fetches the video's transcript text, splits it into chunks, creates embeddings for those chunks, retrieves chunks related to the question, and asks a chat model to answer from that context.

It fetches transcript text only. It does not download the video or audio. The embedding and chat-model calls use OpenAI services and require OPENAI_API_KEY in .env.

## Code walkthrough

1. import sys gives access to command-line values in sys.argv.
2. load_dotenv() loads provider credentials from .env.
3. The LangChain imports provide Document objects, prompt templates, an in-memory vector store, OpenAI chat and embedding integrations, and a text splitter. YouTubeTranscriptApi fetches transcript snippets.
4. video_id = sys.argv[1] reads the first value after the script name.
5. YouTubeTranscriptApi().fetch(video_id) requests available transcript snippets for that video.
6. " ".join(snippet.text for snippet in transcript.snippets) extracts snippet text and joins it into one string.
7. RecursiveCharacterTextSplitter(...).split_text(text) divides the transcript into chunks targeting 700 characters, with 100 characters of overlap.
8. The list comprehension wraps each chunk in a LangChain Document.
9. InMemoryVectorStore.from_documents(...) embeds and indexes the chunks. OpenAIEmbeddings sends embedding requests to the provider.
10. similarity_search(sys.argv[2], k=4) retrieves up to four chunks matching the user's question.
11. ChatPromptTemplate.from_template(...) creates slots for retrieved context and the question.
12. prompt | ChatOpenAI(...) composes the prompt with the response model. chain.invoke(...) fills both slots.
13. "\n".join(...) combines the retrieved text with newlines. reply.content extracts the final answer text.

## Run the example

From the project root, after activating the virtual environment and adding OPENAI_API_KEY to .env:

~~~sh
python 15-youtube-chatbot/example.py VIDEO_ID "What is the video about?"
~~~

Use only the video ID, not the full URL. This simplified script expects both command-line arguments. It should be improved with argument validation, transcript-language handling, clearer empty-transcript messages, and explicit API error handling before being used by other people.

## Application flow

YouTube video ID + question -> fetch transcript -> split into chunks -> embed and index chunks -> retrieve relevant chunks -> construct grounded prompt -> model answers -> display answer.

The vector store is in memory, so every run fetches and re-embeds the transcript again. A production app could cache transcript/chunks or use persistent storage, while respecting source and provider terms.

## Ten real-world uses

1. **Lecture Q&A:** Lecture ID and student question -> retrieve transcript moments -> answer with timestamps -> student jumps to the source.
2. **Meeting recording search:** Authorized recording transcript -> chunk with speaker/time metadata -> retrieve discussion -> show excerpt and timestamp.
3. **Product demo assistant:** Demo video -> index transcript -> answer setup questions from the demonstration -> link to the relevant moment.
4. **Webinar follow-up:** Webinar transcript -> retrieve the segment about a topic -> draft a follow-up response -> staff reviews it.
5. **Interview research:** Interview transcript -> retrieve statements by topic -> show speaker and time metadata -> researcher checks context.
6. **Accessibility support:** Transcript -> index segments -> let viewers search for spoken content -> open matched caption region.
7. **Training video helpdesk:** Training library -> retrieve instructions from relevant videos -> guide employee to the right lesson segment.
8. **Podcast search:** Episode transcript -> index topics and timecodes -> answer “where did they discuss X?” -> return episode timestamp.
9. **Video archive discovery:** Archive transcripts -> query across many videos -> retrieve matching clips -> editor selects material.
10. **Compliance training:** Approved training transcript -> retrieve policy explanation -> answer learner questions with cited video moments -> compliance team validates content.

## Risks and improvements

A transcript may be missing, unavailable in the chosen language, inaccurate, or too short. The example does not include timestamps in the indexed documents, so its answers cannot reliably cite a playback location. Add timestamp metadata to chunks for a user-facing chatbot. Limit video IDs to sources the user is allowed to process, and avoid sending sensitive transcript text to an external API without approval.

## Glossary

- **Transcript snippet:** Text segment returned by the transcript service.
- **Chunk:** Portion of transcript used for retrieval.
- **Embedding:** Numerical representation used to compare query and passage meaning.
- **In-memory store:** Index that exists only for the current process.
- **Context:** Retrieved transcript text supplied to the model.
- **Grounded answer:** Response intended to rely on the retrieved context.

