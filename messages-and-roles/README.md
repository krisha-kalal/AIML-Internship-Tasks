# Messages and Roles

## Messages

Messages are the fundamental unit of context for models in LangChain. They represent the input and output of models, carrying both the content and metadata needed to represent the state of a conversation when interacting with an LLM.

Messages are objects that contain:
- Role: Identifies the message type (e.g. system, user).
- Content: Represents the actual content of the message (like text, images, audio, documents, etc.).
- Metadata: Optional fields such as response information, message IDs, and token usage.

LangChain provides a standard message type that works across all model providers, ensuring consistent behavior regardless of the model being called. The simplest way to use messages is to create message objects and pass them to a model when invoking.

**Text prompts:** Text prompts are simple strings used when sending a single request to a model without needing conversation history.

Example:
```python
response = model.invoke("Explain Machine Learning.")
```

**Message prompts:** Message prompts use a list of message objects to represent a conversation. They are useful when providing system instructions, maintaining conversation history, or working with multimodal content.

Example:
```python
from langchain.messages import SystemMessage, HumanMessage, AIMessage
messages = [
    SystemMessage("You are a helpful assistant."),
    HumanMessage("What is Machine Learning?"),
    AIMessage("Machine Learning is a branch of AI.")
]
```

**Dictionary format:** Messages can also be represented using dictionaries instead of creating message objects directly. This format follows the role-based structure used by OpenAI chat completions.

Example:
```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Explain LangChain."},
    {"role": "assistant", "content": "LangChain is a framework for building LLM applications."}
]
```

Common role values:
- system: Provides instructions to guide the model's behavior.
- user: Represents input from the user.
- assistant: Represents a response from the model.
- tool: Represents the result returned by a tool.

## Message Types

1. **SystemMessage**

A `SystemMessage` represent an initial set of instructions that primes the model’s behavior. You can use a system message to set the tone, define the model’s role, and establish guidelines for responses.

2. **AIMessage**

An `AIMessage` represents the output of a model invocation. They can include multimodal data, tool calls, and provider-specific metadata that you can later access. AIMessage objects are returned by the model when calling it, which contains all of the associated metadata in the response.

Providers weigh/contextualize types of messages differently, which means it is sometimes helpful to manually create a new AIMessage object and insert it into the message history as if it came from the model.

**Tool calls:** When a model decides to use a tool, its AIMessage contains information about the requested tool, its name, arguments, and a unique tool call ID. The tool_calls attribute provides details about the tools requested by the model. The actual tool execution is handled separately.

**Token count:** An AIMessage can contain token usage information in its usage_metadata attribute. Token usage availability and the exact metadata returned depend on the model provider.

It may return information such as:
- input_tokens: Number of tokens used in the input.
- output_tokens: Number of tokens generated in the response.
- total_tokens: Total input and output tokens.

**Finish reason:** The response_metadata attribute provides additional information about the model response, such as the model name, finish reason, and provider-specific details. The exact metadata depends on the provider and its LangChain integration.

A finish reason indicates why the model stopped generating its response. Examples include:
- stop: The model completed its response.
- length: The output reached its token limit.
- tool_call: The model requested a tool call.

**Streaming and chunks:** When using stream(), the model returns multiple AIMessageChunk objects instead of one complete AIMessage. The chunks can be combined using "+" to create a complete message.

3. **HumanMessage**

A `HumanMessage` represents user input and interactions. They can contain text, images, audio, files, and any other amount of multimodal content. When an agent adds a human message that the user did not type, such as a conversation summary, it can mark the message with notification metadata.

**Text content:** A normal string passed directly to invoke() is also treated as a shortcut for a single HumanMessage.

Example:
```python
response = model.invoke([HumanMessage("What is machine learning?")])
``` 

**Message metadata:** Additional information can be added to a message using fields such as name and id.

Example:
```python
human_msg = HumanMessage(
    content="Hello!",
    name="alice",  # Optional: identify different users
    id="msg_123",  # Optional: unique identifier for tracing
)
```

4. **ToolMessage**

For models that support tool calling, AI messages can contain tool calls. Tool messages are used to pass the results of a single tool execution back to the model.  Tools can generate `ToolMessage` objects directly. Below, we show a simple example. Read more in the tools guide.

When middleware creates a tool message instead of running the tool, it can mark the message with notification metadata. For example, human-in-the-loop middleware marks the tool message for a reject or respond decision.

### How ToolMessage links to a tool call

A tool interaction generally follows these steps:
1. The user sends a request.
2. The model returns an AIMessage containing a tool call.
3. The application executes the requested tool.
4. The tool result is returned using a ToolMessage.
5. The model receives the tool result and generates its final response.

The tool_call_id connects a ToolMessage to the specific tool call it answers. It must match the ID provided in the corresponding AIMessage.

### Example
```python
from langchain.messages import AIMessage, ToolMessage, HumanMessage
# Model requests a tool
ai_message = AIMessage(
    content="",
    tool_calls=[
        {
            "name": "get_weather",
            "args": {"location": "Ahmedabad"},
            "id": "call_123"
        }
    ]
)
# Tool execution result
tool_message = ToolMessage(
    content="The weather is sunny.",
    name="get_weather",
    tool_call_id="call_123"
)
# Continue the conversation
messages = [
    HumanMessage("What's the weather in Ahmedabad?"),
    ai_message,
    tool_message
]
response = model.invoke(messages)
print(response.content)
```

Here, "call_123" is the unique ID connecting the tool result to the original tool call. Without the matching ID, the model cannot correctly associate the tool response with that request.

## Message Content

A message's content represents the actual data sent to or returned by the model. It can contain a simple string or a list of content blocks. Content can be text, images, audio, video, files and documents, other structured data.

### Standard content blocks

LangChain provides standard content blocks to represent different types of content consistently across model providers. The "content_blocks" property provides a standardized representation of the message content.

Common content block types include:
text: Represents normal text content. 
image: Represents image data. 
file: Represents files such as PDF documents. 
audio: Represents audio data. 
video: Represents video data. 
reasoning: Represents reasoning information when provided by a supported model. 

#### Image content block

An image can be provided through a URL or other supported formats.
```python
message = HumanMessage(
    content_blocks=[
        {"type": "text", "text": "Describe this image."},
        {
            "type": "image",
            "url": "image_url"
        }])
response = model.invoke([message])
print(response.content)
```

#### File content block

Files such as PDF documents can also be included in a message.
```python
message = HumanMessage(
    content_blocks=[
        {"type": "text", "text": "Summarize this document."},
        {
            "type": "file",
            "url": "file_url"
        }])
response = model.invoke([message])
print(response.content)
```

Note: Image and file inputs require a model provider that supports the corresponding formats. The exact supported formats and input methods vary between providers.

### Accessing content blocks

```python
response = model.invoke("Explain LangChain.")
print(response.content)
print(response.content_blocks)
```

- `content` provides the raw message content.
- `content_blocks` provides the standardized content block representation.

This makes it easier to work with different types of model outputs using a consistent structure.

---

*Notes | Day 41*