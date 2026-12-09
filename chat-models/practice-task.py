# groq
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    model="openai/gpt-oss-120b", 
    model_provider="groq",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
    timeout=120,
    max_tokens=500,
    max_retries=6
)

# invoke()
response = model.invoke("What are chat models in langchain?")
print(response.content)

# stream()
for i in model.stream("What are chat models in langchain?"):
    print(i.text, end="|", flush=True)

# batch()
responses = model.batch([
    "What is the invoke() method in a chat model?",
    "How do you use the stream() method in a chat model?",
    "What is the batch() method in a chat model?"
])
for i in responses:
    print(i.content)


# ollama
from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="llama3.2", 
    model_provider="ollama",
    temperature=0.7,
    timeout=120,
    max_tokens=500,
    max_retries=6
)

# invoke()
response = model.invoke("What are chat models in langchain?")
print(response.content)

# stream()
for i in model.stream("What are chat models in langchain?"):
    print(i.text, end="|", flush=True)

# batch()
responses = model.batch([
    "What is the invoke() method in a chat model?",
    "How do you use the stream() method in a chat model?",
    "What is the batch() method in a chat model?"
])
for i in responses:
    print(i.content)