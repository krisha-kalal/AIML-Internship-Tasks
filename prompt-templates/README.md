# Prompt Templates and ChatPromptTemplate

## PromptTemplate

PromptTemplate is used to create reusable prompts with a single text string and dynamic placeholders. Values inside "{}" are replaced with actual inputs at runtime.

### Example

```python
from langchain_core.prompts import PromptTemplate
prompt = PromptTemplate.from_template("Explain {topic} in simple words.")
result = prompt.invoke({"topic": "Machine Learning"})
print(result.text)
```

- from_template() creates a prompt using a string.
- invoke() takes a dictionary containing the required input variables.
- The output is a formatted prompt ready to be passed to a model.

## ChatPromptTemplate

ChatPromptTemplate is used to create prompts containing multiple role-tagged messages instead of a single text string.

It supports roles such as:
- system: Sets the model's behavior and instructions.
- human: Represents user input.
- ai: Represents the assistant's previous response.

### Example 1: Creating ChatPromptTemplate using array of tuples

```python
from langchain_core.prompts import ChatPromptTemplate
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI tutor."),
    ("human", "Explain {topic} in simple words.")
])
result = prompt.invoke({"topic": "LangChain"})
print(result)
```

- The output is a ChatPromptValue containing formatted message objects.

### Example 2: Creating ChatPromptTemplate using respective PromptTemplate

```python
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
chatprompt2 = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("You are a helpful assistant with a {personality} personality"),
    HumanMessagePromptTemplate.from_template("{input}")
])
```

## ChatPromptTemplate with tuples

ChatPromptTemplate.from_messages() accepts a list of message representations. A common approach is using tuples containing the message role and its template.

### Example

```python
from langchain_core.prompts import ChatPromptTemplate
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}."),
    ("human", "Explain {topic}.")
])
messages = chat_prompt.invoke({
    "role": "Python tutor",
    "topic": "Functions"
})
response = model.invoke(messages)
print(response.content)
```

Here:
- Each tuple contains a role and its message template.
- Variables are replaced using the dictionary passed to invoke().
- The formatted messages are passed to the chat model.

## MessagesPlaceholder

MessagesPlaceholder is used to insert a list of messages into a chat prompt. It is commonly used to include previous conversation history.

### Example

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])
history = [
    ("human", "What is Python?"),
    ("ai", "Python is a programming language.")
]
messages = chat_prompt.invoke({
    "chat_history": history,
    "question": "What is it used for?"
})
response = model.invoke(messages)
print(response.content)
```

- variable_name: Specifies the key that contains the message history.
- optional: If set to True, the history can be omitted and an empty message list is used.
- n_messages: Can limit how many recent messages are included.

By default, MessagesPlaceholder is required. To make it optional:
```python
MessagesPlaceholder(
    variable_name="chat_history",
    optional=True
)
```

## Chains

A chain connects multiple LangChain components so that the output of one component becomes the input of the next. For example, a prompt template can be connected to a model to create a simple chain.

### Example

```python
from langchain_core.prompts import ChatPromptTemplate
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Explain {topic}.")
])
chain = prompt | model
response = chain.invoke({"topic": "Artificial Intelligence"})
print(response.content)
```

The "|" operator connects the components:
1. The prompt receives the input dictionary.
2. The template formats the messages.
3. The model receives the formatted messages.
4. The final response is returned.

## Runnable

A Runnable is a standard interface used by LangChain components to execute and connect operations. Prompt templates and chat models implement the Runnable interface, allowing them to be combined using the "|" operator.

Common Runnable methods:
- invoke(): Processes a single input and returns one output.
- batch(): Processes multiple inputs.
- stream(): Returns output chunks as they are generated.

### Example

```python
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
prompt = PromptTemplate.from_template("Explain {topic} in simple words.")
chain = prompt | model | StrOutputParser()
response = chain.invoke({"topic": "Runnable in Langchain"})
print(response)
```

- StrOutputParser() converts the model's response into plain text.

Note: Since prompt templates are Runnables, they can be directly connected to models and output parsers without manually formatting and passing each component's output.

---

*Notes | Day 42*