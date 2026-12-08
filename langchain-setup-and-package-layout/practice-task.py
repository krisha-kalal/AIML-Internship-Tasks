from dotenv import load_dotenv
import os
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))

prompt = HumanMessage(content="Explain LangChain in simple words.")
response = model.invoke([prompt])
print(response.content)