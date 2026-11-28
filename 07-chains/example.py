from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()
prompt = ChatPromptTemplate.from_template("Define {term} for a beginner.")
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
definition_chain = prompt | model | StrOutputParser()
definition = definition_chain.invoke({"term": "chain"})
print(definition)


# --- Code notes ---
# prompt: Asks for a beginner-friendly definition using the {term} slot.
# model: The hosted chat model that generates the definition.
# definition_chain: Connects prompt -> model -> text parser.
# invoke({"term": "chain"}): Fills the prompt slot and runs the chain.
# print(definition): Displays the resulting plain-text answer.
