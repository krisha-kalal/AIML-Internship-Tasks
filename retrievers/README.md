# Retrievers

## Retrievers

Large Language Models (LLMs) are powerful, but they have two key limitations:
- Finite context: they can’t ingest entire corpora at once.
- Static knowledge: their training data is frozen at a point in time.

Retrieval addresses these problems by fetching relevant external knowledge at query time. This is the foundation of RAG, enhancing an LLM’s answers with context-specific information.

A retriever is an interface that returns documents given an unstructured query. It is more general than a vector store. A retriever does not need to be able to store documents, only to return (or retrieve) them. Retrievers can be created from vector stores, but are also broad enough to include other sources. Retrievers accept a string query as input and return a list of Document objects as output.

Example:
```python
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 1, "fetch_k": 2, "lambda_mult": 0.5},
)
retriever.invoke("thud")
```

```python
[Document(metadata={"baz": "bar"}, page_content="thud")]
```

### Parameters of a retriever

1. `search_type`: Chooses how the retriever searches your vector store:
- `similarity` (default): Returns documents closest to the query vector.
- `mmr` (Maximum Marginal Relevance): Balances relevance to the query with diversity so you don't get near-duplicate chunks.
- `similarity_score_threshold`: Only returns documents meeting a minimum relevance score.

2. `search_kwargs`:
- `k` (default 4): Number of final documents to return.
- `fetch_k` (default 20): Number of initial candidates pulled from the vector store before MMR re-ranks them for diversity.
- `lambda_mult` (default 0.5): Controls MMR diversity vs. relevance (1 favors similarity/minimum diversity; 0 favors diversity/maximum diversity).
- `score_threshold`: Minimum similarity score required when search_type="similarity_score_threshold".
- `filter`: Metadata filter dictionary to restrict search to matching documents (such as a specific topic or source).

### Improving retrieval quality

Retrieval quality sets the ceiling for a RAG application: a model can only answer from the context it receives. When answers are incomplete or wrong, the retriever is often the cause, not the model.

Choose a technique: Start with the technique that matches the failure you observe, then layer others as needed. Reranking gives the largest gain for most applications and composes well with a broad first-stage retrieval.

1. Results come from the wrong subset (wrong tenant, date, or category) - **Filter by metadata.**
- Metadata filtering restricts the search to a subset of documents before similarity search runs. It improves precision and reduces latency by shrinking the candidate set, and it is the most reliable way to scope retrieval to a tenant, a date range, a category, or a section.
- Filtering requires that you attach metadata to each chunk at indexing time. Apply a static filter when the scope is fixed. To let the model choose the scope, expose the filter as a tool argument. The model populates it from the conversation. 

2. Relevant documents are missed when phrased differently than the question - **Transform the query.**
- A user question is not always a good search query. It can be vague, conversational, or contain several distinct information needs. Transforming the question into one or more focused queries before retrieval improves recall.
- Generate focused queries with structured output, run a search for each, then merge the results. Retrieve for each generated query and deduplicate the results.

3. Exact names, codes, or rare keywords are missed - **Combine semantic and keyword search.**
- Semantic (dense) search matches meaning, but it can miss exact product codes, identifiers, names, and rare keywords. Keyword (sparse) search matches those terms exactly. Hybrid search runs both and combines the rankings, which improves recall for queries that mix concepts with specific terms.
- Many vector store integrations support hybrid search natively, which is the most efficient option for large corpora. See your vector store integration to enable it, then request hybrid results inside your retrieval tool.
- To combine retrievers, pair the vector store with a keyword retriever such as BM25Retriever and merge the two rankings with reciprocal rank fusion. BM25Retriever requires the rank_bm25 package and builds an in-memory index from the same chunks.

4. Several near-duplicate chunks crowd out other information - **Diversify results with maximal marginal relevance.**
- Plain similarity search can return several near-duplicate chunks, which wastes context on repeated information. Maximal marginal relevance (MMR) selects results that are both relevant to the query and diverse from one another.
- Use the vector store’s maximal marginal relevance search in place of similarity_search. MMR fetches fetch_k candidates by similarity, then selects k that balance relevance against redundancy. Not all vector stores implement MMR; check vector store integration.

5. Results are roughly relevant but poorly ordered - **Rerank retrieved documents.**
- Embedding similarity is a coarse relevance signal, so the top result by similarity is not always the most relevant. A reranker scores each candidate against the query directly and reorders them, which usually produces the largest single quality gain. Use two-stage retrieval: fetch a broad candidate set with similarity search, then rerank down to a small, high-precision set.
- Call a reranker inside the tool. For example, we can use `CohereRerank`.

### Types of RAG Retrieval

- **Dense Retrieval:** Uses vector embeddings to find documents based on semantic similarity. (Meanings and relation between the words)
- **Sparse Retrieval:** Uses keyword-based techniques such as BM25 to find documents containing relevant terms. (Exact word or term matching)
- **Hybrid Retrieval:** Combines dense and sparse retrieval to use both semantic meaning and keyword matching. Hybrid retrieval can improve search quality because a query may contain important keywords that dense retrieval alone does not rank highly.

---

*Notes | Day 46*