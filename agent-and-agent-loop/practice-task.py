from langchain_ollama import ChatOllama
from langchain.agents import create_agent

def get_weather(location:str)->str:
    """Get the weather at a location."""
    return f"It's sunny in {location}."

model = ChatOllama(model="llama3.2")
agent = create_agent(
    model=model, tools=[get_weather],
    system_prompt="You are a helpful weather assistant."
)

result = agent.invoke({
    "messages":[{"role":"user", "content":"What's the weather like in Ahmedabad?"}]
})

for i in result["messages"]:
    print("\n",i)
    print("Type:",i.type,"message")
    print("Content:",i.content)