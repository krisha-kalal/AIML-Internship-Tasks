from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import PIIMiddleware,HumanInTheLoopMiddleware,ToolCallLimitMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langgraph.types import Command
from dotenv import load_dotenv
from langchain_core.messages import AIMessage,HumanMessage
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langgraph.prebuilt import create_react_agent

load_dotenv()

vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
)

retriever = vectorstore.as_retriever(search_kwargs={"k":3})

@tool
def search_index(query:str)->str:
    """Search the RAG document index for relevant information."""
    info = retriever.invoke(query)
    return "\n\n".join(i.page_content for i in info)

@tool
def calculate(radius:float)->float:
    """Return area of circle to a given radius."""
    return f"Area of circle with {radius} is: {3.14*radius*radius}"

@tool
def send_summary(summary:str)->str:
    """Print a summary. This is a simulated sending tool."""
    print("\nSending summary:", summary)
    return "Summary sent successfully!"

agent = create_agent(
    model=ChatOllama(model="llama3.2"), tools=[calculate,send_summary,search_index], 
    checkpointer=InMemorySaver(),
    system_prompt=(
        "You are a research assistant. "
        "Answer simple personal questions using the conversation history. "
        "Do not search the RAG index for personal information. "
        "Use search_index only for questions about information in the documents. "
        "Use calculate when asked to calculate the area of a circle. "
        "Use send_summary when asked to send a summary. "
        "For a summary, first search the relevant documents, then prepare a short summary and pass it to send_summary. "
        "Never claim a summary was sent unless the tool executes. "
        "If information is unavailable, say you don't know."
    ),
    middleware=[PIIMiddleware("email", strategy="redact", apply_to_input=True),
                HumanInTheLoopMiddleware(interrupt_on={"send_summary":True}),
                ToolCallLimitMiddleware(run_limit=5, exit_behavior="end")]
)

config1 = {"configurable": {"thread_id": "research_1"}}
result = agent.invoke(
    {"messages": [{"role": "user", "content": "My name is Taylor."}]},config=config1
)
print("\nResponse:", result["messages"][-1].content)
result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is my name?"}]},config=config1
)
print("\nMemorized response:", result["messages"][-1].content)

config2 = {"configurable":{"thread_id":"research"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"What is my name?"}]},config=config2
)
print("\nNew conversation:", result["messages"][-1].content)

config3 = {"configurable":{"thread_id":"summary"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send me a summary of the book: the silent patient."}]},config=config3
)
if "__interrupt__" in result:
    print("\nApproving...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"approve"}]}),
        config=config3
    )
print("\nApproved! Summary:", result["messages"][-1].content)

config4 = {"configurable":{"thread_id":"summary_reject"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send me a summary of the book: the silent patient."}]},config=config4
)
if "__interrupt__" in result:
    print("\nRejecting...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"reject"}]}),
        config=config4
    )
print("\nRejected result:", result["messages"][-1].content)

config5 = {"configurable":{"thread_id":"calculation"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Calculate the area of a circle with radius 89."}]},config=config5
)
print("\nArea calculation:", result["messages"][-1].content)

config6 = {"configurable":{"thread_id":"summary"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send me a summary of machine learning."}]},config=config6
)
if "__interrupt__" in result:
    print("\nApproving...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"approve"}]}),
        config=config6
    )
print("\nApproved! Summary:", result["messages"][-1].content)

config7 = {"configurable":{"thread_id":"summary_reject"}}
result = agent.invoke(
    {"messages": [{"role":"user", "content":"Send me a summary for machine learning."}]},config=config7
)
if "__interrupt__" in result:
    print("\nRejecting...")
    result = agent.invoke(Command(resume={"decisions":[{"type":"reject"}]}),
        config=config7
    )
print("\nRejected result:", result["messages"][-1].content)

# @tool
# def calculate(radius:float) -> float:
#     """Calculate the area of a circle."""
#     return f"Area of circle with radius {radius} is: {3.14 * radius * radius}"
# responses = iter([
#     AIMessage(content="",
#         tool_calls=[
#             {
#                 "name": "calculate",
#                 "args": {"radius":47.2},
#                 "id": "call_1",
#                 "type": "tool_call",
#             }
#         ],
#     ),
#     AIMessage(content="The area of a circle with radius 47.2 is: 6940.8064."),
# ])
# fake_llm = GenericFakeChatModel(messages=responses)
# agent = create_react_agent(fake_llm, tools=[calculate])
# result = agent.invoke({"messages": [HumanMessage(content="What is the area of a circle with radius 47.2?")]})
# for msg in result["messages"]:
#     print(f"{msg.type.upper()}: {msg.content or msg.tool_calls}")