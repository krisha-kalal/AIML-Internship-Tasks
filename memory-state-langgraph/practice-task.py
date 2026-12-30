from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

model = ChatOllama(model="llama3.2")
agent = create_agent(
    model=model,tools=[],checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant."
)

config1 = {"configurable": {"thread_id": "1"}}
print("With checkpointer:")
response = agent.invoke(
    {"messages": [{"role":"user", "content":"My name is Taylor."}]}, config=config1
)
print(response["messages"][-1].content)
response = agent.invoke(
    {"messages": [{"role":"user", "content":"What is my name?"}]}, config=config1
)
print(response["messages"][-1].content)

config2 = {"configurable": {"thread_id": "2"}}
print("Without checkpointer:")
response = agent.invoke(
    {"messages": [{"role":"user", "content":"What is my name?"}]}, config=config2
)
print(response["messages"][-1].content)