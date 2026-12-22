# Reranking and Contextual Compression

## Reranking

Reranking is a second-pass step in search and Retrieval-Augmented Generation (RAG) pipelines that takes a rough shortlist of retrieved documents and reorders them with a more accurate relevance model before handing the top results to a user or LLM.

Examples:
1. Cohere Reranker
2. Flash Reranker

### Two-Stage Retrieval

Reranking is commonly used in a two-stage retrieval process:
1. **Initial Retrieval:** Retrieve a broad set of documents from the vector store (for example, top 20).
2. **Reranking:** A reranker evaluates the query against each retrieved document and reorders them based on relevance.
3. **Final Selection:** Keep only the top few documents (for example, top 3) and pass them to the LLM.

The initial retriever focuses on finding a broad set of possible matches, while the reranker focuses on selecting the most relevant ones.

### Cost and Latency

- Reranking adds an extra processing step, so it increases response time.
- It may also add API or model inference costs, depending on the reranker.
- A reranker evaluates each retrieved document against the query, which is more computationally expensive than comparing pre-computed embeddings.
- Despite the extra cost, reranking can improve relevance and reduce irrelevant context passed to the LLM.

## Contextual Compression

Context overflow is one of the biggest challenges in any RAG based application.

The challenge with retrieval is that usually you don’t know the specific queries your document storage system will face when you ingest data into the system. This means that the information most relevant to a query may be buried in a document with a lot of irrelevant text. Passing that full document through your application can lead to more expensive LLM calls and poorer responses.

Contextual compression is meant to fix this. Instead of immediately returning retrieved documents as-is, you can compress them using the context of the given query, so that only the relevant information is returned. “Compressing” here refers to both compressing the contents of an individual document and filtering out documents wholesale.

### ContextualCompressionRetriever

LangChain provides `ContextualCompressionRetriever` to apply compression after initial retrieval.

It requires two components:
1. **Base Retriever:** Retrieves the initial set of documents.
2. **Document Compressor:** Filters irrelevant documents or extracts relevant information from them.

**Example:**
```python
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import EmbeddingsFilter
compressor = EmbeddingsFilter(embeddings=embeddings, k=3)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=retriever
)
docs = compression_retriever.invoke("question")
```

### Types of Document Compressors

**1. Contextual compression with an `LLMChainExtractor`**
- Uses an LLM to extract only the parts of a document relevant to the query.
- Can remove irrelevant text while keeping useful information.
- Makes an additional LLM call for each document being processed, which increases latency and cost.

**Example:**
```python
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
import warnings
warnings.filterwarnings("ignore")
documents = TextLoader("state_of_the_union.txt").load()
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
texts = text_splitter.split_documents(documents)
retriever = FAISS.from_documents(texts, HuggingFaceEmbeddings()).as_retriever()
docs = retriever.get_relevant_documents(
    "What did the president say about Ketanji Brown Jackson?"
)
pretty_print_docs(docs)
```

**2. Contextual compression with an `EmbeddingsFilter`**
- Compares document embeddings with the query embedding.
- Filters out documents that are not sufficiently relevant.
- Usually cheaper and faster than LLM-based extraction because it does not require an LLM call for every document.
- Primarily filters whole documents rather than extracting specific sentences or passages.

**Example:**
```python
from langchain.retrievers.document_compressors import EmbeddingsFilter
from langchain.embeddings import HuggingFaceBgeEmbeddings
embeddings = HuggingFaceBgeEmbeddings() 
embeddings_filter = EmbeddingsFilter(embeddings=embeddings, similarity_threshold=0.76)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=embeddings_filter, base_retriever=retriever
)
compressed_docs = compression_retriever.get_relevant_documents(
    "What did the president say about Ketanji Jackson Brown"
)
pretty_print_docs(compressed_docs)
```

**3. Stringing compressors and document transformers together**

Using the DocumentCompressorPipeline we can also easily combine multiple compressors in sequence. Along with compressors we can add BaseDocumentTransformers to our pipeline, which don’t perform any contextual compression but simply perform some transformation on a set of documents. For example TextSplitters can be used as document transformers to split documents into smaller pieces, and the EmbeddingsRedundantFilter can be used to filter out redundant documents based on embedding similarity between documents.

- splitter (create small chunks)
- redundant filter (remove similar docs — embedded)
- relevant filter (relevant to query)

---

*Notes | Day 50*