from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

load_dotenv()


class Review(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"] = Field(description="Overall tone")
    summary: str = Field(description="One-sentence review summary")


model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
structured_model = model.with_structured_output(Review)
result = structured_model.invoke("The battery lasts all day, but the phone is expensive.")
print(result.sentiment, result.summary)


# --- Code notes ---
# Review: A Pydantic schema describing the expected fields in the response.
# Literal[...]: Restricts sentiment to one of the listed strings.
# Field(description=...): Documents what each field should contain.
# with_structured_output(Review): Requests data matching the Review schema.
# result.sentiment and result.summary: Read the validated fields.
