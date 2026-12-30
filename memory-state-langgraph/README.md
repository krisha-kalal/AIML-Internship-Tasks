# Memory and State, and an Intro to LangGraph

## Short-Term Memory

Short-term memory allows an application to remember previous interactions within the same conversation. In LangGraph, it is stored as part of the graph's state and managed using a **checkpointer**.
- **Thread:** A conversation identified by a unique `thread_id`.
- **Checkpointer:** Saves and retrieves graph state between executions.
- **Thread ID:** Allows LangGraph to load the correct conversation history.

### InMemorySaver

`InMemorySaver` stores checkpoints in memory. It is useful for development, testing, and debugging, but its data is lost when the application stops.

```python
from langgraph.checkpoint.memory import InMemorySaver
checkpointer = InMemorySaver()
```

**Example: Saving conversation state**
```python
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage, AIMessage
def chatbot(state):
    question = state["messages"][-1].content
    return {"messages": [AIMessage(content=f"You asked: {question}")]}
builder = StateGraph(MessagesState)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)
graph = builder.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "user-1"}}
graph.invoke({"messages": [HumanMessage(content="What is Python?")]}, config)
result = graph.invoke({"messages": [HumanMessage(content="Where is it used?")]}, config)
print(result["messages"])
```

Both invocations use the same `thread_id`, so the second invocation continues with the state saved from the first one. Using a different `thread_id` creates a separate conversation.

### Database-Backed Checkpointers

For production applications, use a database-backed checkpointer instead of `InMemorySaver`. For example, LangGraph provides `PostgresSaver` for PostgreSQL.

```bash
pip install -U langgraph-checkpoint-postgres "psycopg[binary]"
```

```python
from langgraph.checkpoint.postgres import PostgresSaver
DB_URI = "postgresql://user:password@localhost:5432/database"
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    checkpointer.setup()
    graph = builder.compile(checkpointer=checkpointer)
```

`checkpointer.setup()` initializes the required database tables.

### Managing long conversation history

As conversations grow, message history can exceed the LLM's context window. Sending too many messages can also increase token usage and response time. These techniques help control the amount of context sent to the model without losing important information.

Common ways to manage conversation history:
1. **Trimming:** Remove older or unnecessary messages while keeping the most relevant recent messages.
2. **Summarization:** Replace older messages with a shorter summary that preserves important information.
3. **Filtering:** Keep only messages relevant to the current request.

---

## Introduction to LangGraph

LangGraph is a framework for building stateful applications and workflows using graphs. It provides control over how different steps execute and how information moves between them.

A LangGraph workflow consists of three main components:

**1. State**
State is the shared snapshot of information maintained throughout graph execution.
- Defines the data available to different nodes.
- Usually defined using `TypedDict` or another supported schema.
- Nodes read the current state and return updates to it.

**2. Nodes**
Nodes are Python functions that perform individual tasks in a graph.
- Receive the current state as input.
- Perform operations such as calling an LLM or processing data.
- Return updates to the state.

**3. Edges**
Edges define how execution moves between nodes.
- **Fixed Edges:** Connect one node to another in a predefined order.
- **Conditional Edges:** Choose the next node based on a condition or the current state.
In simple terms:
- State stores the information.
- Nodes perform the work.
- Edges decide what runs next.

## Building a langgraph workflow

A basic LangGraph workflow follows these steps:
1. Define the state schema.
2. Create node functions.
3. Build a graph using `StateGraph`.
4. Connect nodes using edges.
5. Compile the graph.
6. Invoke the compiled graph with input data.

**Example:**
```python
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
class State(TypedDict):
    message: str
def greet(state: State):
    return {"message": "Hello," + state["message"]}
builder = StateGraph(State)
builder.add_node("greet", greet)
builder.add_edge(START, "greet")
builder.add_edge("greet", END)
graph = builder.compile()
result = graph.invoke({"message": "World"})
print(result)
```

**Important methods:**
- `StateGraph(State)`: Creates a graph builder using the defined state.
- `add_node()`: Adds a function to the graph.
- `add_edge()`: Defines a fixed connection between nodes.
- `add_conditional_edges()`: Defines conditional transitions.
- `compile()`: Validates and prepares the graph for execution. A checkpointer can also be attached here.
- `invoke()`: Executes the compiled graph with input data.

### Graph Execution Flow

Start ---> Node: greet ---> Ends

A checkpointer can be attached during compilation to save graph state and support short-term memory across invocations using a `thread_id`.

---

*Notes | Day 54*