from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()
prompt = ChatPromptTemplate.from_template("Explain {topic} in {style} language.")
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
reply = model.invoke(prompt.format_messages(topic="vectors", style="simple"))
print(reply.content)


# --- Code notes ---
# ChatPromptTemplate: Defines a reusable prompt with replaceable values.
# {topic} and {style}: Slots filled by the values passed to format_messages().
# ChatOpenAI: Sends the completed prompt to a hosted chat model.
# reply.content: Extracts and displays the model's text response.
