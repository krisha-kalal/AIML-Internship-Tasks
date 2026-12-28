# Evaluating RAG

## Evaluation Metrics

Evaluation metrics help check if the system retrieves relevant information, gives accurate answers and meets performance goals while also guiding improvements and model comparisons.

### Types of evaluation metrics

RAG evaluation should check retrieval and answer generation separately.

**1. Retrieval Evaluation**
- Checks whether the retriever returned the correct or relevant chunks.
- Hit Rate@K checks whether at least one expected relevant chunk appears in the top K results.
- Context Recall checks whether the retrieved context contains the information needed to answer the question.
- Context Precision checks whether the retrieved chunks are relevant and ranked appropriately.

**2. Generation Evaluation**
- Checks whether the generated answer is correct and relevant.
- Checks whether the answer is supported by the retrieved context.
- Identifies unsupported information or hallucinations.

A system can retrieve the correct chunk but still generate an incorrect answer. Similarly, a correct answer does not necessarily mean the retriever found the expected source.

#### Types of retrieval level metrics

1. **Recall@k and Precision@k:**
- **Recall@k:** Measures the proportion of all relevant documents found within the top k retrieved results.
- **Precision@k:** Measures the proportion of relevant documents among the top k retrieved results.

2. **MRR (Mean Reciprocal Rank):** Measures how high the first relevant document appears in the ranked results across multiple queries. A higher MRR means relevant results appear closer to the top.

3. **MAP (Mean Average Precision):** Measures the average precision across multiple queries, considering the positions of all relevant documents in the ranked results.

4. **Normalized Discounted Cumulative Gain (nDCG):** Evaluates the quality of ranked results by giving higher importance to relevant documents appearing near the top. It also supports graded relevance, where documents can have different relevance scores.

5. **Similarity Measures (Cosine, BM25):**
- **Cosine Similarity:** Measures how similar two vectors are by calculating the cosine of the angle between them. It is commonly used to compare query and document embeddings.
- **BM25:** A keyword-based ranking algorithm that scores documents based on query term matches, term frequency, inverse document frequency, and document length.

6. **Hit Rate:** Measures how often at least one relevant document is retrieved for a query within the selected results. A higher hit rate means relevant information is found for more queries.

7. **Recall:** Measures the proportion of all relevant documents that were successfully retrieved, regardless of their ranking position.

8. **Precision:** Measures the proportion of retrieved documents that are actually relevant.

9. **F1 Score:** Represents the harmonic mean of precision and recall. It balances both metrics into a single score.

#### Types of generation level metrics

These metrics evaluate the quality of the generated answer.
1. **Answer Correctness:** Checks whether the generated answer matches the expected answer.
2. **Answer Relevance:** Checks whether the answer addresses the user's question.
3. **Faithfulness:** Checks whether the answer is supported by the retrieved context.
4. **Groundedness:** Checks whether the answer is based on the provided evidence.

## Creating an evaluation dataset

Before evaluating a RAG application, create a small hand-made test dataset containing questions with their expected answers and relevant source pages.

**Example:**
| Question | Expected Answer | Expected Source |
|---|---|---|
| What is a contract? | An agreement enforceable by law. | Page 2 |
| What is a proposal? | A willingness to do or abstain from doing something to obtain another's assent. | Page 1 |
| What is consideration? | Something done or promised in return for a promise. | Page 10 |

This dataset acts as a fixed benchmark for testing the RAG pipeline.

## RAGAS

RAGAS (Retrieval-Augmented Generation Assessment) is a framework used to evaluate RAG applications through different metrics.

### Important RAGAS metrics

1. **Faithfulness:** Measures whether the generated answer is supported by the retrieved context.
2. **Context Precision:** Measures whether relevant retrieved chunks are ranked higher than irrelevant chunks.
3. **Context Recall:** Measures whether the retrieved context contains the information needed to answer the question.
4. **Answer Relevancy:** Measures how relevant the generated answer is to the user's question.

RAGAS helps identify whether a problem comes from retrieval or answer generation.

## LangSmith

LangSmith is a platform for tracing, debugging and evaluating LLM applications. It allows us to create evaluation datasets, run experiments and compare different versions of a RAG pipeline.

### LangSmith Evaluators

1. **Correctness:** Compares the generated answer with the expected reference answer.
2. **Answer Relevance:** Checks whether the response addresses the user's question.
3. **Groundedness:** Checks whether the response is supported by the retrieved context.
4. **Retrieval Relevance:** Checks whether the retrieved documents are relevant to the input question.

Evaluators can use LLM-as-a-judge or code-based checks to assign scores.

## Repeated evaluation

Evaluation should be performed after every major change to the RAG pipeline.

For example, changes to:
- Chunk size and overlap
- Embedding models
- Retrieval methods (vector, BM25, hybrid)
- Reranking and contextual compression
- Prompt and LLM

Run the same evaluation dataset after each change and compare the results. This helps identify whether an update actually improves retrieval and answer quality instead of relying on a few manual queries.

---

*Notes | Day 52*