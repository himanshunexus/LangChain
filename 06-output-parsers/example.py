from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()
prompt = ChatPromptTemplate.from_template("Give one short fact about {subject}.")
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
chain = prompt | model | StrOutputParser()
print(chain.invoke({"subject": "the Moon"}))


# --- Code notes ---
# ChatPromptTemplate: Creates a prompt with a {subject} input slot.
# ChatOpenAI: Generates a response using the configured hosted model.
# StrOutputParser: Converts the model message into plain text.
# The | operator connects the prompt, model, and parser into one chain.
# invoke(): Supplies the subject and runs each step in order.
