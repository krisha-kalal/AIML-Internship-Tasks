from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
import os

persistent_directory = "chroma_db"
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

if os.path.exists(persistent_directory):
    db = Chroma(persist_directory=persistent_directory, embedding_function=embeddings)
else:
    pdf = PyPDFLoader("The-Indian-Contract-Act-1872.pdf").load()
    webpage = WebBaseLoader(web_paths=["https://en.wikipedia.org/wiki/Machine_learning"]).load()
    documents = pdf + webpage
    splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    db = Chroma.from_documents(chunks, embeddings, persist_directory=persistent_directory)

retriever = db.as_retriever(search_kwargs={"k": 3})
model = ChatOllama(model="llama3.2")

print("\nPlain Retriever Answer:")
docs1 = retriever.invoke("What is supervised learning?")
for i, doc in enumerate(docs1, 1):
    content = doc.page_content.split('\n')[0][:80]
    print(f"Query 1 Doc {i}: {content}")

docs2 = retriever.invoke("How is it used?")
for i, doc in enumerate(docs2, 1):
    content = doc.page_content.split('\n')[0][:80]
    print(f"Query 2 Doc {i}: {content}")

@tool
def search_documents(query: str) -> str:
    """Search the loaded documents for relevant information."""
    print(f"Agent searching for: '{query}'")
    docs = retriever.invoke(query)
    if not docs:
        return "No relevant documents found."
    return "\n\n".join([f"- {i.page_content}" for i in docs])

agent = create_react_agent(
    model=model,
    tools=[search_documents],
    checkpointer=MemorySaver(),
    prompt=(
        "You are a helpful assistant that answers questions using only the search_documents tool. "
        "When the user asks a follow-up question using pronouns like 'it' or 'that', use the conversation history to search for the actual topic."
    )
)

config = {"configurable": {"thread_id": "chat_id_1"}}

print("\nAgent Answer:")
for q in ["What is supervised learning?", "How is it used?"]:
    print(f"You asked: {q}")
    res = agent.invoke({"messages": [("user", q)]}, config=config)
    print(f"Answer: {res['messages'][-1].content}")