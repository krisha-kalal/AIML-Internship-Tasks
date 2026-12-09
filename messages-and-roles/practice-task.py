import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

model = init_chat_model(
    model="openai/gpt-oss-120b", 
    model_provider="groq",
    api_key=os.getenv("GROQ_API_KEY")
)

conversation = [
    SystemMessage("You are a helpful assistant."),
    HumanMessage("Explain types of machine learning in short."),
    AIMessage("There are three main types of machine learning: supervised learning, unsupervised learning, and reinforcement learning. Supervised learning uses labeled data to train models, unsupervised learning finds patterns in unlabeled data, and reinforcement learning involves training agents to make decisions based on rewards and penalties."),
    HumanMessage("Can you give a short example of each type?")
]

response = model.invoke(conversation)
print("Model response:\n", response.content)
print("\nUsage metadata:\n", response.usage_metadata)