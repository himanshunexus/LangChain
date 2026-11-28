# LangChain Course — CampusX playlist companion

This workspace contains one study folder for each of the 18 videos in the linked playlist. Each folder has a small runnable example and a `NOTES.md` glossary that explains the code line by line and defines its important words and symbols.

## Setup

Use Python 3.11 or newer. The examples do not download model weights. Model-backed lessons use the OpenAI API when run and need an API key; lessons based on parsing, splitting, tools, and retrieval can be studied without a key. The local vector-store examples use tiny sample documents and do not need a separate database server.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
# Add your provider key to .env only if you run a model-backed lesson.
python 04-prompts/example.py
```

Review the cost and privacy terms of any model provider before sending text to its API. Do not commit `.env`.

## Lessons

| # | Video | Study folder | Instructor video | Original code/source |
|---|---|---|---|---|
| 01 | Introduction to LangChain | [01-introduction](./01-introduction/) | [Watch](https://www.youtube.com/watch?v=nlz9j-r0U9U) | Concepts and course overview |
| 02 | LangChain Components | [02-components](./02-components/) | [Watch](https://www.youtube.com/watch?v=-xSJA8-o6Eg) | Concepts and component map |
| 03 | LangChain Models | [03-models](./03-models/) | [Watch](https://www.youtube.com/watch?v=HdcLE8JuMrA) | [CampusX model code](https://github.com/campusx-official/langchain-models) |
| 04 | Prompts in LangChain | [04-prompts](./04-prompts/) | [Watch](https://www.youtube.com/watch?v=3TGqlQxpuU0) | [CampusX prompt code](https://github.com/campusx-official/langchain-prompts) |
| 05 | Structured Output | [05-structured-output](./05-structured-output/) | [Watch](https://www.youtube.com/watch?v=y5EmRr1O1h4) | [CampusX structured-output code](https://github.com/campusx-official/langchain-structured-output) |
| 06 | Output Parsers | [06-output-parsers](./06-output-parsers/) | [Watch](https://www.youtube.com/watch?v=Op6PbJZ5b2Q) | [CampusX parser code](https://github.com/campusx-official/langchain-output-parsers) |
| 07 | Chains | [07-chains](./07-chains/) | [Watch](https://www.youtube.com/watch?v=5hjrPILA3-8) | [CampusX chain code](https://github.com/campusx-official/langchain-chains) |
| 08 | Runnables, part 1 | [08-runnables-basics](./08-runnables-basics/) | [Watch](https://www.youtube.com/watch?v=u3b-W1NgYa4) | [CampusX runnable code](https://github.com/campusx-official/langchain-runnables) |
| 09 | Runnables, part 2 | [09-runnables-composition](./09-runnables-composition/) | [Watch](https://www.youtube.com/watch?v=47nc0n-e4_w) | [CampusX runnable code](https://github.com/campusx-official/langchain-runnables) |
| 10 | Document Loaders | [10-document-loaders](./10-document-loaders/) | [Watch](https://www.youtube.com/watch?v=bL92ALSZ2Cg) | [CampusX loader code](https://github.com/campusx-official/langchain-document-loaders) |
| 11 | Text Splitters | [11-text-splitters](./11-text-splitters/) | [Watch](https://www.youtube.com/watch?v=SEWS9P4ODmc) | [CampusX splitter code](https://github.com/campusx-official/langchain-text-splitters) |
| 12 | Vector Stores | [12-vector-stores](./12-vector-stores/) | [Watch](https://www.youtube.com/watch?v=k13WK0bxQP0) | See the instructor's [LangChain repositories](https://github.com/campusx-official?tab=repositories) |
| 13 | Retrievers | [13-retrievers](./13-retrievers/) | [Watch](https://www.youtube.com/watch?v=pJdMxwXBsk0) | See the instructor's [LangChain repositories](https://github.com/campusx-official?tab=repositories) |
| 14 | Retrieval Augmented Generation | [14-rag-concepts](./14-rag-concepts/) | [Watch](https://www.youtube.com/watch?v=X0btK9X0Xnk) | Concepts and architecture |
| 15 | YouTube Chatbot with RAG | [15-youtube-chatbot](./15-youtube-chatbot/) | [Watch](https://www.youtube.com/watch?v=J5_-l7WIO_w) | [Video description](https://www.youtube.com/watch?v=J5_-l7WIO_w) links to the original code |
| 16 | Tools in LangChain | [16-tools](./16-tools/) | [Watch](https://www.youtube.com/watch?v=etnLX7m2MiA) | See the instructor's [LangChain repositories](https://github.com/campusx-official?tab=repositories) |
| 17 | Tool Calling | [17-tool-calling](./17-tool-calling/) | [Watch](https://www.youtube.com/watch?v=EzYaFF7ahKw) | See the instructor's [LangChain repositories](https://github.com/campusx-official?tab=repositories) |
| 18 | End-to-End Agent | [18-agent](./18-agent/) | [Watch](https://www.youtube.com/watch?v=gm_lQG8fYjI) | See the instructor's [LangChain repositories](https://github.com/campusx-official?tab=repositories) |

## Accuracy note

These are original, compact study examples organized around each video's topic. They are not claimed to be word-for-word transcriptions of the instructor's screen or a copy of every demonstration. Use the instructor-code links above for the exact accompanying source when available; this companion code favors current APIs, small local samples, and lower resource use.
# LangChain
