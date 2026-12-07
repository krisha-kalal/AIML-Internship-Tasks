import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
response = client.chat.completions.create(
    messages=[{"role": "user", "content": "What are the model providers?"}],
    model="openai/gpt-oss-120b",
)
print("Response from Groq:\n")
print(response.choices[0].message.content)

import ollama

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": "What are the model providers?"}],
)
print("Response from Ollama:\n")
print(response.message.content)