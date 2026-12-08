# LangChain Setup, Packages, and Environment Variables

## Introduction to LangChain

LangChain is an open-source framework for developing applications powered by Large Language Models (LLMs). It provides reusable components for working with language models, prompts, tools, and AI agents. It also supports integrations with different model providers, making it easier to build LLM applications.

LangChain 1.0 focuses on building AI agents with a simpler package structure and improved customization.

## Installing LangChain and Provider Packages

LangChain 1.0 requires Python 3.10 or newer.
To install LangChain, use:
```bash
pip install -U langchain
```

LangChain supports different LLM providers. A separate provider integration package is installed depending on the model we want to use.

For example, to use other providers we can:
```bash
pip install -U langchain-openai
pip install -U langchain-google-genai
pip install -U langchain-groq
```

### Langchain Packages

- **langchain:** Provides the main framework and agent-building functionality.
- **langchain-core:** Provides the core interfaces and building blocks used by LangChain and its integrations.
- **Provider packages:** Connect LangChain to specific LLM providers, such as OpenAI, Anthropic, and Google.
- **langchain-classic:** Contains older LangChain functionality that was moved out of the main package in version 1.0.

## langchain-core

"langchain-core" is the foundational package of the LangChain ecosystem. It provides the common interfaces, abstractions, and utilities that allow different LangChain components and provider integrations to work together.

LangChain and its provider integrations use common interfaces from langchain-core. For example, different providers have their own chat model implementations, but they can follow common LangChain interfaces. This makes it easier to switch between providers and connect different components without rewriting the entire application.

"langchain-core" provides the common foundation that allows different parts of the LangChain ecosystem to work together.

### Features of "langchain-core"

- **Messages:** Standard message types used for communication with chat models.
- **Prompts:** Components for creating and managing model prompts.
- **Models:** Base interfaces for working with language models and chat models.
- **Documents:** Standard document structures used in applications such as RAG.
- **Output Parsers:** Components for converting model responses into structured formats.
- **Runnables:** A common interface for connecting and executing different components.
- **Tools:** Interfaces for defining tools that an LLM can use.
- **Retrievers and Vector Stores:** Common interfaces for retrieving relevant documents and searching stored information.
- **Callbacks:** Support for monitoring and tracking model and application execution.

## langchain-classic

In LangChain 1.0, the main "langchain" package was simplified to focus on essential functionality for building AI agents. Older and legacy features were moved into a separate package called "langchain-classic" to keep the main package smaller and more focused.

### Features of "langchain-classic"

- **Legacy Chains:** Older chain implementations used to connect multiple LLM operations.
- **Older Retrievers:** Previous retriever implementations, such as "MultiQueryRetriever".
- **Output Parsers:** Older parsers that help repair or retry malformed model outputs, such as "OutputFixingParser" and "RetryOutputParser".
- **Indexing API:** Older document indexing functionality.
- **Hub Module:** Functionality for managing and sharing prompts programmatically.

### Installing langchain-classic

If an existing project uses these older components, install the package separately:
```bash
pip install -U langchain-classic
```

### Newer version "import" changes

In earlier versions, some components were imported directly from "langchain". In version 1.0, their imports need to be updated to use "langchain_classic".

**Example:**

Old import:
```python
from langchain.chains import ...
from langchain.retrievers import ...
```

Updated import:
```python
from langchain_classic.chains import ...
from langchain_classic.retrievers import ...
```

Note: Not everything from older versions was moved to "langchain-classic". New agent development should generally use the current APIs provided by "langchain".

## Setting provider API Keys as environment variables

An API key is a unique credential used to authenticate an application when accessing an external API. When working with LLM providers, we need to configure the corresponding API key so that LangChain can communicate with the provider.

Environment variables allow us to store configuration values outside our Python source code.

### Setting an API key

**Windows PowerShell:**
```powershell
$env:GROQ_API_KEY="your-api-key"
```

This command set the environment variable for the current terminal session.

### Using a .env file

We can also store environment variables in a ".env" file.

First, install the dotenv package:
```bash
pip install python-dotenv
```

Create a ".env" file:
```env
GROQ_API_KEY=your-api-key
```

Load the environment variables in python:
```python
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
print("API key loaded:", api_key is not None)
```

"load_dotenv()" loads variables from the ".env" file, while "os.getenv()" retrieves their values.

### Using an API key with LangChain

After configuring the API key, we can initialize an Groq chat model using LangChain.

```python
from langchain_groq import ChatGroq
model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)
response = model.invoke("Explain LangChain in simple words.")
print(response.content)
```

The Groq integration reads the "GROQ_API_KEY" environment variable to authenticate requests.

---

*Notes | Day 40*