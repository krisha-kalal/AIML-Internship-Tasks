# Hybrid Search (BM25 + Vector) and the Ensemble Retriever

## Hybrid Search

Hybrid search is an information retrieval approach that combines keyword-based full-text search (lexical matching) with semantic search (vector similarity). Practically, it means a query can match documents because they contain the right terms and/or because they express the right meaning (even if the wording differs).

In simple terms, one can think of it like this:
- Lexical retrieval: “Do these documents contain the words I typed (or related words)?”
- Semantic retrieval: “Do these documents mean something similar to what I typed?”

These two retrieval methods produce scores on different scales, so hybrid search systems typically use a fusion strategy to merge them into one ranking, for example, using reciprocal rank fusion (RRF).

### Sparse Retrieval

Sparse retrieval works with words, not meaning. Documents are treated as bags of words. Order does not matter. Grammar does not matter. Only counts matter. Also known as "keyword search" (e.g. BM25).

### Dense Retrieval

Dense retrieval matches meaning. Text is converted into vectors of numbers. These vectors are called embeddings. Also known as "semantic search" (e.g. vector embeddings).

## Reciprocal Rank Fusion (RRF)

Reciprocal Rank Fusion is a rank aggregation method that combines rankings from multiple sources into a single, unified ranking. In the context of RAG, these sources typically use different retrieval models or approaches.

### The RRF Formula

The core of RRF is captured in its formula: RRF(d) = Σ(r ∈ R) 1 / (k + r(d))
where:
- d is a document
- R is the set of rankers (retrievers)
- k is a constant (typically 60)
- r(d) is the rank of document d in ranker r

### How RRF Works in RAG

1. User Query: The process begins when a user inputs a question or query.
2. Multiple Retrievers: The query is sent to multiple retrievers. These could be different retrieval models (e.g., dense, sparse, hybrid).
3. Individual Rankings: Each retriever produces its own ranking of relevant documents.
4. RRF Fusion: The rankings from all retrievers are combined using the RRF formula.
5. Final Ranking: A unified ranking is produced based on the RRF scores.
6. Generation: The generative model uses the top-ranked documents to produce the final answer.

## EnsembleRetriever

Ensemble retriever that ensemble the results of multiple retrievers by using weighted Reciprocal Rank Fusion.

It combines results from multiple search retrievers and merges them into a single ranked list, usually using RRF. It improves retrieval accuracy by pairing complementary search methods—most commonly a keyword retriever like BM25 with a semantic vector retriever.

### Key Parameters of EnsembleRetriever

- `retrievers`: A list of retrievers to ensemble.
- `weights`: Relative importance per retriever (defaults to equal weights, e.g., 0.5 and 0.5 for two retrievers). A list of weights corresponding to the retrievers. Defaults to equal weighting for all retrievers.
- `c`: A constant added to the rank, controlling the balance between the importance of high-ranked items and the consideration given to lower-ranked items.
- `id_key`: The key in the document's metadata used to determine unique documents. If not specified, page_content is used.

## Vector Search

Vector search is a way of finding similar items based on meaning. Vector search converts data — like text, images, or audio — into numerical representations called embeddings (vectors). These embeddings capture the semantic meaning of the content.

Think of embeddings as coordinates in a high-dimensional space. Items that are similar in meaning are placed close together, while unrelated items are far apart. When you search, the query is also converted into a vector, and the search engine looks for items whose vectors are nearest to the query vector.

## Sparse vs. Dense Retrieval

- **Sparse retrieval (BM25):** Works well for exact keywords, names, product codes, technical terms, and identifiers.
- **Dense retrieval (embeddings):** Works well when the query and document use different words but express similar meanings.
- **Hybrid retrieval:** Combines both methods to improve coverage when a query contains both specific terms and broader concepts.

Neither method is always better. Their effectiveness depends on the documents and the type of queries.

## BM25Retriever

`BM25Retriever` uses the BM25 ranking algorithm to retrieve documents based on keyword relevance.

**Installation:**
```bash
pip install -U rank_bm25 langchain-community
```

**Example:**
```python
from langchain_community.retrievers import BM25Retriever
# Build an in-memory BM25 index from document chunks
bm25_retriever = BM25Retriever.from_documents(chunks)
# Retrieve the top 3 matching documents
bm25_retriever.k = 3
results = bm25_retriever.invoke("What is machine learning?")
```

- `from_documents(chunks)` builds the BM25 index from the supplied documents.
- `k` controls the number of documents returned.
- The index is stored in memory and must be rebuilt when the application starts again.

## Native Hybrid Search

Some vector stores provide built-in hybrid search, combining keyword and vector retrieval within the same search system.

When your vector store supports native hybrid search, prefer using that integration instead of manually combining separate retrievers. The implementation and configuration depend on the vector store.

---

*Notes | Day 49*