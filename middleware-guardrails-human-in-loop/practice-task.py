from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.agents.middleware import PIIMiddleware, HumanInTheLoopMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

@tool
def send_email(email:str)->str:
    """Send a message to the given email address."""
    return f"Message sent successfully to {email}!"

agent = create_agent(
    model=ChatOllama(model="llama3.2"), tools=[send_email], checkpointer=InMemorySaver(),
    middleware=[
        PIIMiddleware("email", strategy="redact", apply_to_input=True),
        HumanInTheLoopMiddleware(interrupt_on={"send_email":True})
    ]
)

config1 = {"configurable":{"thread_id":"test_approve"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send an email to taylorswift123@gmail.com"}]},
    config=config1
)
if "__interrupt__" in result:
    print("Paused! Approving...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"approve"}]}), config=config1)
    print(f"Result: {result['messages'][-1].content}")

config2 = {"configurable":{"thread_id":"test_reject"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send an email to taylorswift123@gmail.com"}]},
    config=config2
)
if "__interrupt__" in result:
    print("Paused! Rejecting...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"reject"}]}), config=config2)
    print(f"Result: {result['messages'][-1].content}")