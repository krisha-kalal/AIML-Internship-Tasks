# Tools

## What are tools?

Tools are functions that can be called by LLM and serve as LLMs interface to the world. They enhance the capabilities of LLM systems. There are several uses of tools.

Tools can process information and text through specific calculations and logic more effectively than just using an LLM. Tools can take action and observe outcomes. Tools can utilize APIs and libraries for performing certain tasks.They can access data and gather information from sources. There are many built-in tools in LangChain for common tasks like doing Google search or working with SQL databases. Tools allow us to build AI agents where LLM achieves goals by doing reasoning and taking suitable actions. Apart from agents, Tools can be used in chains for adding functionalities.

### @tool decorator

The tool decorator is an easy way to create tools. You have to define a function and its signature after the @tool keyword. You must include a docstring which will serve as the function description and help LLM in understanding its use.

**Example:**
```python
from langchain_core.tools import tool
@tool
def calculate_percentage_marks(marks_obtained: int, marks_total: int) -> float:
  """Calculate Percentage using Marks Obtained and Total Marks"""
  percentage = (marks_obtained*100.0)/marks_total
  percentage = round(percentage,2)
  return percentage
print(calculate_percentage_marks.invoke({"marks_obtained": 670, "marks_total": 850}))
```

### Tool calling in langchain

When a LangGraph agent decides it needs external data, it emits one or more tool calls as part of an AI message. Each tool call includes:
- **name:** the tool being invoked (e.g. "get_weather", "calculator").
- **args:** the structured arguments passed to the tool.
- **id:** a unique identifier linking the call to its result.

The agent runtime executes the tool, and the result comes back as a `ToolMessage`. The useStream hook unifies all of this into a single toolCalls array you can render directly.

**Setting up useStream:** The first step is wiring up `useStream` to your agent backend. The hook returns reactive state including a toolCalls array that updates in real time as the agent streams. Each entry in the toolCalls array is an `AssembledToolCall` object.

A call is "incomplete" when it has no result and no run is streaming one: the run stopped, failed, or waits on an interrupt. Check `stream.interrupt` to tell a call that waits on an approval from one whose run ended. A run that resumes the call makes it "running" again.

---

*Notes | Day 53*