# Document Loaders and the Document Object

## Document Object

The Document object in LangChain stores a piece of text along with its associated metadata. It is mainly used in document processing and RAG workflows.

It contains two main fields:
- **page_content**: Stores the actual text or content of the document.
- **metadata**: Stores additional information about the document, such as its source, page number, title, or category.

### Example

```python
from langchain_core.documents import Document
document = Document(
    page_content="Hello, world!",
    metadata={"source": "https://example.com"}
)
print(document.page_content)
print(document.metadata)
```

## Document Loader

A Document Loader is used to load data from different sources, such as PDFs, websites, text files, and databases.

It converts the extracted content into LangChain Document objects, which can then be processed, split, embedded, and stored in a vector database.

### Loading a PDF using PyPDFLoader

PyPDFLoader extracts text from PDF files and converts it into Document objects. By default, it loads PDF content page by page.

**Installation:**

```bash
pip install -U langchain-community pypdf
```

**Example:**

```python
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("sample.pdf")
documents = loader.load()
print(documents[0].page_content)
print(documents[0].metadata)
```

The metadata generally includes the PDF's source path and page number.

### Loading a webpage using WebBaseLoader

WebBaseLoader extracts text content from webpages and converts it into Document objects.

**Installation:**

```bash
pip install -U langchain-community beautifulsoup4
```

**Example:**

```python
from langchain_community.document_loaders import WebBaseLoader
loader = WebBaseLoader("https://example.com")
documents = loader.load()
print(documents[0].page_content)
print(documents[0].metadata)
```

The metadata can include the source URL, page title, description, and language.

## Metadata

Metadata helps identify where a document or a particular piece of information came from.

- **Source:** Identifies the original file path or website URL.
- **Page Number:** Identifies the page from which the extracted content came.
- **Citations:** Helps provide references so users can verify the information in the original document.
- **Filtering:** Helps retrieve documents based on properties such as source, category, or document type.

For example, in a RAG application, metadata can help display the PDF filename and page number alongside an answer generated from the retrieved content.

## Adding custom metadata before splitting

We can add our own metadata fields to documents before passing them to a text splitter.

This is useful for storing additional information such as document category, author, department, or document ID.

### Example

```python
from langchain_core.documents import Document
documents = [
    Document(
        page_content="LangChain helps build LLM applications.",
        metadata={"source": "notes.pdf", "page": 0}
    )
]
for doc in documents:
    doc.metadata["category"] = "AI/ML"
    doc.metadata["topic"] = "LangChain"
print(documents[0].metadata)
```

When documents are split, their metadata is generally copied to the resulting chunks. This allows each chunk to retain information about its original source.

---

*Notes | Day 43*