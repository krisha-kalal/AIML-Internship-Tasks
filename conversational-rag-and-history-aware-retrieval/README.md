# Conversational RAG and History-Aware Retrieval

## Conversational RAG

Conversational RAG combines Retrieval-Augmented Generation (RAG) with conversation history. It allows users to ask follow-up questions while keeping the context of previous interactions.

Unlike basic RAG, which processes each question independently, Conversational RAG considers earlier messages to understand the user's intent.

## History-Aware Retrieval

History-aware retrieval uses previous messages to understand the current question before searching the vector store.

In, history-aware RAG, there's one crucial extra step called query reformulation. It is the step where an LLM rewrites a follow-up question using prior chat turns into a standalone search query before hitting your retriever.

### Why history matters?

Consider this conversation:
- User: "What is machine learning?"
- Assistant: Explains machine learning.
- User: "What are its types?"

If the retriever receives only the follow-up question, "What are its types?", it may retrieve unrelated documents because the question does not mention machine learning.

The system needs to understand the conversation and form a standalone search query, such as "What are the types of machine learning?"

### Agentic retrieval in langchain

In LangChain 1.x, an agent can use a retrieval function as a tool.

- The model receives the conversation and the latest question.
- It decides whether retrieval is needed.
- It generates a suitable search query based on the conversation.
- It calls the retrieval tool with that query.
- The retrieved documents are used to generate the answer.

**Example:**
```python
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
@tool
def search_documents(query: str) -> str:
    """Search documents for information related to the query."""
    docs = retriever.invoke(query)
    return "\n\n".join(doc.page_content for doc in docs)
agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-120b"),
    tools=[search_documents],
    system_prompt="Answer using retrieved documents when needed."
)
result = agent.invoke({
    "messages": [{"role": "user", "content": "What is machine learning?"}]
})
print(result["messages"][-1].content)
```

The model can formulate the retrieval query itself instead of relying on a separately written query-rewriting chain.

## Conversation memory with checkpointers

A checkpointer saves the agent's state between interactions, allowing it to remember previous messages.

### Checkpointer and thread_id

- **Checkpointer:** Saves conversation state so it can be reused in later interactions.
- **thread_id:** Identifies a conversation and connects its saved state across multiple calls.
- Each conversation should use a consistent, unique `thread_id`.

**Example:**
```python
checkpointer = InMemorySaver()
agent = create_agent(
    model=model,
    tools=[search_documents],
    checkpointer=checkpointer
)
config = {"configurable": {"thread_id": "conversation_1"}}
response = agent.invoke(
    {"messages": [{"role": "user", "content": "What is machine learning?"}]},
    config=config
)
response = agent.invoke(
    {"messages": [{"role": "user", "content": "What are its types?"}]},
    config=config
)
print(response["messages"][-1].content)
```

Using the same `thread_id` allows the agent to continue the same conversation. A different ID creates a separate conversation.

`InMemorySaver` stores checkpoints in memory and does not survive an application restart. For persistent storage, use a database-backed checkpointer such as SQLite or PostgreSQL.

## Managing long conversation histories

As conversations grow, sending every previous message to the model can exceed its context window.

Long histories can also increase token usage, response time, and cost.

Common ways to manage conversation history:
1. **Trimming:** Remove older or unnecessary messages while keeping recent context.
2. **Summarization:** Replace older messages with a shorter summary containing important information.
3. **Message Filtering:** Keep only messages relevant to the current task.

The goal is to retain useful context without sending the entire conversation to the model every time.

---

*Notes | Day 51*