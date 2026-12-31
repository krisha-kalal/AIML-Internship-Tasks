# Middleware, Guardrails, and Human-in-the-Loop Basics

## Middleware

Middleware allows developers to control and customize different stages of an agent's execution. It is added to `create_agent()` using the `middleware` parameter. Middleware hooks run inside the agent loop, before or after model calls and tool calls. They can inspect or modify inputs and outputs, handle errors, or stop execution.

### Where middleware runs?

A basic agent loop:
1. The model receives the conversation.
2. The model decides whether to call a tool.
3. The tool executes and returns a result.
4. The model processes the result and generates a response.

Middleware can run around these steps:
- Before and after the agent starts.
- Before and after model calls.
- Before and after tool calls.

### Built-in Middleware

LangChain provides several prebuilt middleware:
| Middleware | Purpose |
|---|---|
| `PIIMiddleware` | Detects and handles sensitive personal information. |
| `ModelRetryMiddleware` | Retries failed model calls. |
| `ToolRetryMiddleware` | Retries failed tool calls. |
| `ModelFallbackMiddleware` | Uses another model if the primary model fails. |
| `SummarizationMiddleware` | Summarizes conversation history when it grows too long. |
| `ModelCallLimitMiddleware` | Limits the number of model calls. |
| `ToolCallLimitMiddleware` | Limits the number of tool calls. |
| `HumanInTheLoopMiddleware` | Pauses tool execution for human review. |

Middleware can be combined in the same agent:
```python
from langchain.agents import create_agent
from langchain.agents.middleware import ToolRetryMiddleware
agent = create_agent(
    model=model, tools=[search_tool], middleware=[ToolRetryMiddleware(max_retries=3)]
)
```

## PII Middleware

PII stands for **Personally Identifiable Information**. It refers to information that can identify an individual, such as email addresses, credit card numbers, and IP addresses. LangChain provides `PIIMiddleware` to detect and handle sensitive information in agent messages.

**PII handling strategies:**
| Strategy | Description |
|---|---|
| `redact` | Replaces sensitive information with a placeholder. |
| `mask` | Hides part of the information. |
| `hash` | Replaces information with a hash value. |
| `block` | Stops execution when sensitive information is detected. |

**Example:**
```python
from langchain.agents.middleware import PIIMiddleware
agent = create_agent(
    model=model, tools=[],
    middleware=[PIIMiddleware("email", strategy="redact", apply_to_input=True)]
)
```

For example, an email address can be replaced with `[REDACTED_EMAIL]` before the message reaches the model.

PII middleware can also be configured to check model outputs and tool results using `apply_to_output` and `apply_to_tool_results`.

## Guardrails

Guardrails are safety checks used to validate inputs, outputs, and actions performed by an agent. They help prevent sensitive information leakage, inappropriate content, and unwanted operations. These can be implemented using middleware.

### Types of Guardrails

**1. Deterministic Guardrails:** Use predefined rules and conditions to validate content.
- Based on keywords, regular expressions, and explicit checks.
- Fast, predictable, and cost-effective.
- May fail to detect complex or context-dependent violations.

Example:
```python
if "password" in user_input.lower():
    print("Request blocked")
```

**2. Model-Based Guardrails:** Use an LLM or classifier to evaluate content based on its meaning and context.
- Can identify nuanced or context-dependent issues.
- Useful for checking harmful or inappropriate content.
- Slower and more expensive than simple rule-based checks.

Example: An LLM can review a response and classify whether it contains harmful or inappropriate content.

**Difference:** Deterministic guardrails follow predefined rules, while model-based guardrails use a model to judge the content.

Both approaches can be combined to improve safety.

## Human-in-the-Loop

Human-in-the-Loop (HITL) allows a human to review an agent's actions before they are executed. It is useful for sensitive operations such as sending emails, deleting files, executing database changes, or making financial transactions.

**Working:**
1. The agent decides to call a tool.
2. Middleware checks whether the tool requires approval.
3. If approval is required, execution pauses.
4. A human reviews the proposed action.
5. The agent continues based on the human's decision.

### Human decisions

| Decision | Description |
|---|---|
| `approve` | Executes the tool with the original arguments. |
| `edit` | Modifies the tool arguments before execution. |
| `reject` | Rejects the tool call and sends feedback to the agent. |
| `respond` | Provides a human response instead of executing the tool. |

**Example:**
```python
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
agent = create_agent(
    model=model, tools=[send_email], checkpointer=InMemorySaver(),
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"send_email": True})],
)
config = {"configurable": {"thread_id": "user-1"}}
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Send an email"}]}, config=config
)
result = agent.invoke(
    Command(resume={"decisions": [{"type": "approve"}]}), config=config
)
```

The example pauses before executing `send_email`. The human can review the action and approve it before the agent continues.

### Why checkpointer and thread_id are required?

- **Checkpointer:** Saves the graph state when execution is interrupted, allowing it to resume later.
- **Thread ID:** Identifies the conversation and retrieves its saved state when resuming execution.

Without a checkpointer, the agent cannot preserve its state across an interruption. The same `thread_id` must be used when resuming the paused execution. For development, `InMemorySaver` can be used. Production applications should use a persistent checkpointer such as PostgreSQL.

---

*Notes | Day 55*