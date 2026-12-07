# Model Providers such as Gemini, OpenAI, Anthropic, Groq, Ollama, OpenRouter

## Models

LLMs are powerful AI tools that can interpret and generate text like humans. They’re versatile enough to write content, translate languages, summarize, and answer questions without needing specialized training for each task.

In addition to text generation, many models support:
- **Tool calling:** calling external tools (like databases queries or API calls) and use results in their responses.
- **Structured output:** where the model’s response is constrained to follow a defined format.
- **Multimodality:** process and return data other than text, such as images, audio, and video.
- **Reasoning:** models perform multi-step reasoning to arrive at a conclusion.

Models are the reasoning engine of agents. They drive the agent’s decision-making process, determining which tools to call, how to interpret results, and when to provide a final answer.

The quality and capabilities of the model you choose directly impact your agent’s baseline reliability and performance. Different models excel at different tasks - some are better at following complex instructions, others at structured reasoning, and some support larger context windows for handling more information.

LangChain’s standard model interfaces give you access to many different provider integrations, which makes it easy to experiment with and switch between models to find the best fit for your use case.

### Basic usage

Models can be utilized in two ways:
1. **With agents:** Models can be dynamically specified when creating an agent.
2. **Standalone:** Models can be called directly (outside of the agent loop) for tasks like text generation, classification, or extraction without the need for an agent framework.

## Gemini

**Get an API key**

To use the Gemini API, you need to have an API key to authenticate your requests, enforce security limits, and track usage to your account.

Google AI Studio automatically creates a project and API key for new users. You can copy it from the API keys page. If you need a new key, click Create API key in AI Studio and follow the dialog to add a new key-project pair.

Additional projects and projects imported from Google Cloud may need project verification before they can use the free tier.

Set your key as an environment variable:
```python
export GEMINI_API_KEY="YOUR_API_KEY"
```

**Install the SDK and make your first call**
Install the SDK and generate text with a single API call. Install the SDK:
```text
pip install -U google-genai
```

Initialize the client and make a request:
```python
from google import genai
client = genai.Client()
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)
```

## OpenAI

**Setup**
To access OpenAI models you’ll need to install the langchain-openai integration package and acquire an OpenAI Platform API key.

**Installation**
```text
pip install -U langchain-openai
```

**Credentials**
Head to the OpenAI Platform to sign up and generate an API key. Once you’ve done this set the OPENAI_API_KEY environment variable in your environment:

```python
import getpass
import os
if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter your OpenAI API key: ")
```

```python
import os
from langchain.chat_models import init_chat_model
os.environ["OPENAI_API_KEY"] = "sk-..."
model = init_chat_model("gpt-6.1-sol")
response = model.invoke("Why do parrots talk?")
```

## Anthropic

**Sign in to the Claude Console**
Go to the Claude Console and sign in or create an account if you don’t have one.

**Open the API keys page**
In the Claude Console, open the API keys page (platform.claude.com/keys/api-keys).

**Create a key**
Click Create key. If the dialog first offers other ways to connect, click Somewhere else or Continue with an API key. Then, name the key and choose its settings according to you.

**Copy and store the key**
The Console shows the full key only once. Copy it and store it somewhere safe, such as a secrets manager. If you lose it, create a new key.

**Use your Developer API key**
Set the key as an environment variable for your current shell session:
```python
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Groq

Groq runs open-source models on high-speed hardware and offers a generous free tier.

**Get your API key**
1. Go to the Groq Console and sign in with Google or GitHub.
2. Click Create API Key, give it a name, and copy the key (gsk_...).

**Run the Python code**
Initialize the OpenAI client with Groq’s base URL (https://api.groq.com/openai/v1) and your key to query models like llama-3.3-70b-versatile.

## OpenRouter

OpenRouter provides a unified API key to access numerous free and paid models from various providers.

**Get your API key**
1. Sign up at OpenRouter.
2. Navigate to Keys in your profile, create a key, and copy it (sk-or-...).
3. Explore the OpenRouter Free Models directory to select a free model ID ending in :free or use openrouter/free.

**Run the Python code**
Set the base_url to https://openrouter.ai/api/v1, supply your OpenRouter key, and send requests using the openai SDK.

## Ollama

Ollama runs open-source models locally on your machine, avoiding rate limits and cloud fees.

**Install Ollama & Download a Model**
1. Install the desktop app from the Ollama Website.
2. Run ollama run llama3.2 in your terminal to download the model and launch a local session.

**Run the Python code**
Because Ollama operates locally at port 11434, pass "ollama" as a dummy api_key while setting base_url="http://localhost:11434/v1".

---

*Notes | Day 39*