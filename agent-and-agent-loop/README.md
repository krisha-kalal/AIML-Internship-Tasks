# Agents with create_agent and the Agent Loop

## Agent

An AI agent is a system that uses an LLM to understand a task, decide what actions to take, call tools when required, and generate a final response.

Unlike a basic LLM call, an agent can perform multiple steps and use external tools to complete a task.

### create_agent

`create_agent()` is the recommended way to create agents in LangChain 1.x. It creates an agent that can call tools and continue reasoning until the task is completed.

It accepts three important parameters:
- **model:** The LLM used by the agent.
- **tools:** A list of tools the agent can use.
- **system_prompt:** Instructions that define the agent's behavior.

**Example:**
```python
from langchain.agents import create_agent
agent = create_agent(
    model="claude-sonnet-4-6",
    tools=[search_web, analyze_data, send_email],
    system_prompt="You are a helpful research assistant."
)
result = agent.invoke({
    "messages": [
        {"role": "user", "content": "Research AI safety trends"}
    ]
})
```

Here, `create_agent()` creates the agent using the given model, tool, and system prompt. The `invoke()` method sends the user's message and runs the agent.

## Agent Loop

The agent loop is the repeated process through which an agent interacts with the model and executes tools until it produces a final answer.

### How the agent loop works

1. **Model Call:** The agent sends the conversation messages to the model.
2. **Tool Calls:** The model decides whether a tool is required and generates a tool call.
3. **Tool Execution:** The agent executes the requested tool.
4. **Tool Results:** The tool's output is added to the conversation as a `ToolMessage`.
5. **Model Call Again:** The updated messages are sent back to the model.
6. **Final Answer:** The loop continues until the model returns a response without any more tool calls.

### Reading the message list

The result returned by `agent.invoke()` contains the messages generated during execution.

**Example:**
```python
for message in result["messages"]:
    print("Type:", message.type)
    print("Content:", message.content)
    if message.type == "ai" and message.tool_calls:
        print("Tool Calls:", message.tool_calls)
```

The message list helps us inspect each step:
- `HumanMessage`: Contains the user's input.
- `AIMessage`: Contains the model's response and any requested tool calls.
- `ToolMessage`: Contains the output returned by an executed tool.

## create_agent and create_react_agent

Earlier versions of LangGraph used `create_react_agent` from `langgraph.prebuilt` to create tool-calling agents.

With LangChain 1.x, `create_agent` is the recommended replacement.

- `create_agent` is imported from `langchain.agents`.
- `create_react_agent` from `langgraph.prebuilt` is deprecated.
- `create_agent` provides a simpler interface and supports customization through middleware.

## Agents and LangGraph

LangChain agents are built on the LangGraph runtime. This provides support for advanced agent capabilities such as:
1. **Persistence:** Checkpointers can save agent state and conversation history so execution can resume later.
2. **Human-in-the-Loop:** Agent execution can be paused to allow a human to approve, reject, or review tool calls.
3. **Streaming:** Agent execution can be streamed to observe intermediate updates.

These capabilities need to be configured when required. For example, persistence requires a checkpointer, and human approval requires appropriate middleware.

---

*Notes | Day 54*