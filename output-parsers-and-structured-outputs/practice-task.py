from pydantic import BaseModel, Field
from typing import Optional
from langchain_ollama import ChatOllama

class Joke(BaseModel):
    setup: str
    punchline: str
    rating: Optional[int] = Field(default=None, description="rate the joke from 1 to 10")

model = ChatOllama(model="llama3.2", temperature=0)

structured_model = model.with_structured_output(Joke)
response = structured_model.invoke("tell me a joke")
print(response)
print(type(response))

structured_model = model.with_structured_output(Joke, include_raw=True)
response = structured_model.invoke("tell me a joke")
print(response)
print(type(response))