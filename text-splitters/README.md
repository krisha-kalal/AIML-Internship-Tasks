# Text Splitters

## Text Splitters

Working with large documents or unstructured text often creates challenges for language models, as they can only process limited text within their context window.

To address this, LangChain provides Text Splitters which are components that segment long documents into manageable chunks while preserving semantic meaning and contextual continuity.

### Parameters of a text splitter

- `chunk_size`: Max characters per chunk (after splitting).
**Example:**
Imagine this text: Chunking is the process of breaking a large piece of text into smaller, manageable pieces to make it easier to process and analyze.
if the chunk size is 40 characters:
Chunk 1: "Chunking is the process of breaking a"
Chunk 2: "large piece of the text into smaller,"
Chunk 3: "manageable piece to make it easier"
Chunk 4: "to process and analyze."

- `chunk_overlap`: Characters of overlap between chunks to preserve context.
**Example:** If a document is split into 1,000-character chunks with a 200-character overlap:
Chunk 1: Characters 0 to 1,000
Chunk 2: Characters 800 to 1,800 (repeating characters 800–1,000)

- `add_start_index`:  Controls whether each segment's zero-based starting character offset is recorded in its metadata.
**Example:** Using the same text with chunk_size=40 and chunk_overlap=0, setting add_start_index=True adds a 'start_index' key to each chunk's metadata:
Chunk 1: "Chunking is the process of breaking a" → metadata: {'start_index': 0} (starts at character 0 of the original text)
Chunk 2: "large piece of text into smaller," → metadata: {'start_index': 38} (starts at character 38 of the original text)
Chunk 3: "manageable pieces to make it easier" → metadata: {'start_index': 72}
Chunk 4: "to process and analyze." → metadata: {'start_index': 108}

#### How to set chunk_size and chunk_overlap

A common start is 1000 characters with 200 overlap, or overlap of 10% to 20% of chunk size.

- **chunk_size:** Aim to fit within the model's token limit (e.g., Open AI models like text-davinci-003 or gpt-3.5-turbo typically have token limits ranging from 4000 to 6000) but small enough for efficient processing. Common values range from 200 to 500 tokens per chunk for embedding tasks.

- **chunk_overlap:** Generally, overlap is set to 10%-20% of the chunk size to ensure continuity. This overlap ensures that the last few tokens of one chunk carry over to the next chunk, preserving context for embedding or search tasks

### Types of Text Splitters

#### CharacterTextSplitter

The CharacterTextSplitter divides text into chunks of a fixed character length using a specified separator like spaces or newlines. It’s simple, fast and suitable for unstructured text where consistent chunk size is important.

Ideal for short, unstructured text like FAQs or chatbot prompts. It is very fast and lightweight. It provides strict control over chunk length.

**Example**
```python
from langchain_text_splitters import CharacterTextSplitter
text = """LangChain is a powerful framework for developing applications powered by language models.
It enables developers to chain together components like LLMs, prompts, and memory to create advanced conversational AI systems."""
splitter = CharacterTextSplitter(
    chunk_size=40,
    chunk_overlap=10,
    separator=" "
)
chunks = splitter.split_text(text.replace("\n", " "))
print("Number of Chunks:", len(chunks))
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:\n{chunk}")
```

#### RecursiveCharacterTextSplitter

RecursiveCharacterTextSplitter intelligently divides text by prioritizing larger boundaries like paragraphs or sentences before resorting to smaller ones like spaces. It recursively ensures chunks are as meaningful as possible without exceeding size limits.

Best for articles, reports or long documents where maintaining readability and context is crucial. It also produces semantically coherent chunks that preserve flow and structure.

**Example**
```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
text = """LangChain is a powerful framework for developing applications powered by language models.
It enables developers to chain together components like LLMs, prompts, and memory to create advanced conversational AI systems."""
splitter = RecursiveCharacterTextSplitter(
    chunk_size=80,
    chunk_overlap=20,
    separators=["\n\n", "\n", ".", " ", ""]
)
chunks = splitter.split_text(text)
print("Number of Chunks:", len(chunks))
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:\n{chunk}")
```

#### TokenTextSplitter

The TokenTextSplitter divides text based on token count instead of characters. It aligns chunking with how LLMs interpret text, ensuring the model doesn’t exceed token limits during processing.

Suitable for LLM applications where token limits (e.g 4096 tokens) must be respected. Token-aware splitting ensures model compatibility and prevents truncation errors.

**Example**
```python
from langchain_text_splitters import TokenTextSplitter
text = """LangChain simplifies working with LLMs by providing modular components like prompts, chains, memory, and tools."""
splitter = TokenTextSplitter(
    chunk_size=10,
    chunk_overlap=2
)
chunks = splitter.split_text(text)
print("Number of Chunks:", len(chunks))
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:\n{chunk}")
```

#### MarkdownTextSplitter

The MarkdownTextSplitter is designed to handle Markdown documents by splitting them along structural elements like headings, subheadings and lists—preserving the original hierarchy and readability.

Ideal for blogs, documentation or technical reports in Markdown format. It retains Markdown formatting and hierarchy for better retrieval but applicable only to `.md` formatted text.

**Example**
```python
from langchain_text_splitters import MarkdownTextSplitter
md_text = """
# LangChain Overview
LangChain helps developers build applications using LLMs.
## Components
- LLMs
- Chains
- Memory
- Agents
"""
splitter = MarkdownTextSplitter(chunk_size=100, chunk_overlap=10)
chunks = splitter.split_text(md_text)
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:\n{chunk}")
```

### Chunk size trade-off

Choosing a chunk size involves a trade-off:
- **Large chunks:** Preserve more context but may combine multiple topics, making retrieval less precise.
- **Small chunks:** Provide more focused information but may lose surrounding context needed to understand the content.
There is no universally best chunk size. It depends on the document and the type of questions being asked.

### Testing chunking strategies

Always test your chunk size and overlap against a fixed set of test questions.
- Prepare questions that represent the queries your application is expected to answer.
- Check whether the correct chunks are retrieved for each question.
- Compare different chunk sizes and overlap values.
- Choose the configuration that retrieves the most relevant information while preserving enough context.

---

*Notes | Day 44*