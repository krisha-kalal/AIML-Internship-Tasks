# Vector Stores (Chroma DB, FAISS) and Persisting Locally

## Vector Stores

Vector stores are databases explicitly designed for efficiently storing and retrieving vector embeddings. They are needed because traditional databases like SQL are not optimized for storing and querying large vector data.

Vector stores can index and quickly search for similar vectors using similarity algorithms, which allows applications to find related vectors given a target vector query.

LangChain provides a unified interface for vector stores, allowing you to:
1. `add_documents`: Add documents to the store.
2. `delete`: Remove stored documents by ID.
3. `similarity_search`: Query for semantically similar documents.

Many vector stores support parameters like:
1. `k`: number of results to return
2. `filter`: conditional filtering based on metadata

### Adding and Searching Documents

The `add_documents()` method adds Document objects to a vector store. The embedding model converts their text into vectors before storage.
The `similarity_search()` method embeds a query and retrieves the most similar documents.

**Example:**
```python
from langchain_core.documents import Document
documents = [
    Document(page_content="Python is a programming language."),
    Document(page_content="Machine learning is a branch of AI."),
    Document(page_content="Chroma is a vector database.")
]
vector_store.add_documents(documents)
results = vector_store.similarity_search(query="What is machine learning?", k=2)
for doc in results:
    print(doc.page_content)
```

## Chroma DB

Chroma DB is an open-source vector store used for storing and retrieving vector embeddings. Its main use is to save embeddings along with metadata to be used later by large language models. Additionally, it can also be used for semantic search engines over text data.

### How does Chroma DB work?

1. First, you have to create a collection similar to the tables in the relations database. By default, Chroma converts the text into the embeddings using all-MiniLM-L6-v2, but you can modify the collection to use another embedding model.
2. Add text documents with metadata and a unique ID to the newly created collection. When your collection receives the text, it automatically converts it into embedding.
3. Query the collection by text or embedding to receive similar documents. You can also filter out results based on metadata.

### Persisting Chroma Locally

Chroma supports local persistence using the `persist_directory` parameter. It saves the collection and its data so they can be accessed again when the program runs later.

**Installation:**
```bash
pip install -U langchain-chroma
```

**Example:**
```python
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents = [
    Document(page_content="Python is a programming language."),
    Document(page_content="Machine learning is a branch of AI.")
]
vector_store = Chroma(
    collection_name="my_collection", 
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
vector_store.add_documents(documents)
results = vector_store.similarity_search(query="What is machine learning?", k=2)
for doc in results:
    print(doc.page_content)
```

To access the stored data in another run, initialize Chroma again with the same `persist_directory`, collection name, and compatible embedding model.

```python
vector_store = Chroma(
    collection_name="my_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
```

The existing collection is loaded instead of starting with an empty in-memory store. Chroma handles persistence automatically; a separate save operation is not required.

## InMemoryVectorStore

InMemoryVectorStore is a simple vector store provided by LangChain for quick experiments and prototypes.
- Stores embeddings and documents in memory.
- Does not require a database or local storage directory.
- Data disappears when the Python process exits.
- Useful for testing semantic search without setting up persistent storage.

**Example:**
```python
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = InMemoryVectorStore(embedding=embeddings)
vector_store.add_documents(documents)
results = vector_store.similarity_search("What is machine learning?", k=2)
for doc in results:
    print(doc.page_content)
```

## FAISS (Facebook AI Similarity Search)

Faiss is an open-source library built for similarity search and clustering of dense vectors. Faiss can be used to build an index and perform searches with remarkable speed and memory efficiency. Additionally, it enhances search performance through its GPU implementations for various indexing methods.

Traditional search engines do a good job of finding exact matches, but they often fall short when it comes to identifying similar items based on content like images, videos, or text. This limitation can hinder the development of applications such as recommendation systems, image searches, and anomaly detection systems. To overcome this limitation, Meta AI developed Faiss.

### How does FAISS work?

1. **Vectorization:** Text is converted into numerical vectors using an embedding model.
2. **Indexing:** FAISS stores and organizes these vectors in an index for efficient searching.
3. **Similarity Search:** A query is converted into a vector and compared against the indexed vectors.
4. **Retrieval:** The index returns the nearest matching vectors, which are mapped back to their original documents.

FAISS supports different index types and search strategies, including exact and approximate nearest-neighbor search.

### Saving and Loading a FAISS Index

FAISS can save its index and associated document data locally so that it does not need to be recreated every time the application runs.

**Installation:**
```bash
pip install -U langchain-community faiss-cpu
```

**Example:**
```python
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = FAISS.from_documents(documents=documents, embedding=embeddings)
vector_store.save_local("faiss_index")
loaded_store = FAISS.load_local(
    "faiss_index", embeddings, allow_dangerous_deserialization=True
)
results = loaded_store.similarity_search("What is machine learning?", k=2)
for doc in results:
    print(doc.page_content)
```

Note: `allow_dangerous_deserialization=True` is required in this loading example because LangChain loads a pickle-backed document (.pkl) store. Only load FAISS files that you created and trust. Never load untrusted index files.

---

*Notes | Day 45*