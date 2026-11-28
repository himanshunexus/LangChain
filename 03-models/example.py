from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
reply = model.invoke("Explain LangChain in one sentence.")
print(reply.content)


# --- Code notes ---
# load_dotenv(): Loads settings from the project’s .env file, including OPENAI_API_KEY.
# ChatOpenAI: Creates LangChain’s connection to an OpenAI chat model.
# model="gpt-4o-mini": Selects the model by its provider model ID.
# temperature=0: Requests less varied answers; it does not guarantee identical outputs.
# model.invoke(...): Sends the prompt to the model and waits for a response.
# reply.content: Gets the response text from the returned message object.
# Keep your API key in .env; never paste it into this Python file.
