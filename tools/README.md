# Tools

## What are tools?

Tools are functions that can be called by LLM and serve as LLMs interface to the world. They enhance the capabilities of LLM systems. There are several uses of tools.

Tools can process information and text through specific calculations and logic more effectively than just using an LLM. Tools can take action and observe outcomes. Tools can utilize APIs and libraries for performing certain tasks. They can access data and gather information from sources. There are many built-in tools in LangChain for common tasks like doing Google search or working with SQL databases. Tools allow us to build AI agents where LLM achieves goals by doing reasoning and taking suitable actions. Apart from agents, Tools can be used in chains for adding functionalities.

### @tool decorator

The tool decorator is an easy way to create tools. You have to define a function and its signature after the @tool keyword. You must include a docstring which will serve as the function description and help LLM in understanding its use.

**Example:**
```python
from langchain_core.tools import tool
@tool
def calculate_percentage_marks(marks_obtained: int, marks_total: int) -> float:
    """Calculate Percentage using Marks Obtained and Total Marks"""
    percentage = (marks_obtained * 100.0) / marks_total
    percentage = round(percentage, 2)
    return percentage
print(calculate_percentage_marks.invoke({
    "marks_obtained": 670,
    "marks_total": 850
}))
```

### Tool calling in LangChain

When a LangGraph agent decides it needs external data, it emits one or more tool calls as part of an AI message. Each tool call includes:
- **name:** the tool being invoked (e.g. "get_weather", "calculator").
- **args:** the structured arguments passed to the tool.
- **id:** a unique identifier linking the call to its result.

The agent runtime executes the tool, and the result comes back as a `ToolMessage`.

The `useStream` is for frontend integration using LangChain's React SDK, not for basic Python tool calling.

Setting up `useStream` is the first step in wiring up the frontend to your agent backend. The hook returns reactive state including a `toolCalls` array that updates in real time as the agent streams. Each entry in the array is an `AssembledToolCall` object.

A call is "incomplete" when it has no result and no run is streaming one: the run stopped, failed, or waits on an interrupt. Check `stream.interrupt` to tell a call that waits on an approval from one whose run ended. A run that resumes the call makes it "running" again.

## Type hints

A type hint in Python is a method used to inform static type checkers and IDEs about the expected type of a variable or expression. Type hints are expressed as annotations in the source code and are not interpreted by the Python interpreter.

**Example:**
```python
def foo(planet: str) -> str:
    return f"Hello {planet}!"
```

In the given example, the type hint `str` following the parameter `planet` indicates that the parameter is expected to be a string, and the type hint `str` after the `->` signifies that the function `foo` returns a string.

In LangChain, Python type hints on a `@tool`-decorated function automatically generate the Pydantic `args_schema` that tells the LLM what arguments to pass and what types they must be.

## bind_tools: telling a model which tools exist and reading tool_calls from the reply

A tool has to be bound to a model before the model can ask for it. `model.bind_tools([get_weather])` returns `model_with_tools`, a model that knows about the tool but does not run it. The other way is `create_agent`, which takes the model and the tools and does this for you.

`model.bind_tools([...])` returns a copy of your LangChain chat model that attaches each tool's name, docstring, and argument schema to every request, and the model's reply exposes requested invocations in `AIMessage.tool_calls` as a list of `{"name", "args", "id"}` dictionaries.

**Example:**
```python
model_with_tools = model.bind_tools([get_weather])
response = model_with_tools.invoke("What's the weather like in Boston?")
for tool_call in response.tool_calls:
    print(f"Tool: {tool_call['name']}")
    print(f"Args: {tool_call['args']}")
```

The model decides which tool to call and generates its arguments, but it does not execute the tool.

```python
model_with_tools = model.bind_tools([my_tool])
reply = model_with_tools.invoke(messages)
result = my_tool.invoke(reply.tool_calls[0])
```

It has four steps:
1. Bind the tool to the model.
2. Send the question and receive the model's tool call.
3. Execute the requested tool.
4. Send the tool result back to the model to generate the final answer.

## ToolMessage

A `ToolMessage` contains the result returned by an executed tool. It is sent back to the model along with the original question and the AI message containing the tool call.

**Example:**
```python
from langchain.messages import HumanMessage
question = HumanMessage("What's the weather like in Boston?")
response = model_with_tools.invoke([question])
tool_call = response.tool_calls[0]
result = get_weather.invoke(tool_call)
answer = model_with_tools.invoke([question, response, result])
print(answer.content)
```

Here, `get_weather.invoke(tool_call)` executes the requested function and returns a `ToolMessage`. Its `tool_call_id` matches the ID of the original tool call, connecting the result to the correct request.

## Writing effective tools

- Keep tools small and narrowly scoped. Each tool should perform one clear task.
- Use descriptive names so the model can understand what the tool does.
- Write clear docstrings because the model uses them to decide when to call a tool.
- Use accurate type hints to define the expected arguments.
- Avoid giving a tool unrelated responsibilities.

---

*Notes | Day 53*