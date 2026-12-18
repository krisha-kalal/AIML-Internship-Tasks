# Query Rewriting and Multi-Query Retrieval

## Query Transformation

By using optimized chunking, hybrid search, reranking, embeddings, and metadata filtering, the retrieval pipeline becomes solid, but there is one variable which can't be controlled yet: **the query**. 

Users ask vague questions, use pronouns that reference earlier turns, combine multiple questions into one, or phrase things differently than the documents do. Query transformation rewrites the input before it hits retrieval so the search layer receives a clean, precise, well-scoped question.

### The 4 Transformation Techniques

1. Query Rewriting

Query rewriting in search refers to modifying a user query before it reaches the server. The intention behind this is to turn the original query into a better, more structured version that matches the language used in the datasets and knowledge bases.

Query rewriting involves changing the structure or wording of the search query to retrieve more relevant documents.

**Example:**
User asks: What about that pricing change?
Rewritten: What is the current pricing policy for SaaS subscriptions?

This resolves vague language and pronouns. It is the single most impactful transformation for conversational interfaces where users assume shared context.

2. Query Expansion

Generate 2 to 3 alternate phrasings of the same question to increase retrieval recall.

**Example:**
Original: What is our parental leave policy?
Expansions: maternity and paternity leave rules / time off for new parents / family leave entitlement

Run retrieval on all variants and merge results before reranking. This catches documents that use different terminology than the user.

3. Query Decomposition

Break a complex multi-part question into separate sub-queries. Retrieve for each independently, then combine context for generation.

**Example:**
Original: How do refunds work and what is the escalation process?
Sub-queries: refund policy and process / escalation process for support issues

This prevents retrieval from averaging across unrelated intents and returning mediocre chunks for both.

4. Contextual Resolution

In multi-turn conversations, the latest message often lacks context. Use conversation history to resolve references before searching.

**Example:**
Turn 1: Tell me about our remote work policy.
Turn 2: What about for contractors?
Resolved query: Remote work policy for contractors.

Without resolution, turn 2 searches for what about for contractors and returns nothing useful.

## Rewrite-Retrieve-Read

Rewrite-Retrieve-Read is a query transformation technique in which an LLM rewrites the original user question before retrieval.

**How it works:**
1. **Rewrite:** The LLM converts the original question into a clearer, retrieval-friendly query.
2. **Retrieve:** The retriever searches the vector store using the rewritten query.
3. **Read:** The LLM uses the retrieved documents as context to generate an answer.

This is useful when the original question is vague, poorly structured, or uses different wording from the indexed documents.

## Multi Query Retrieval

An LLM is used to generate multiple search queries. These search queries can then be executed in parallel, and the retrieved results passed in altogether. This is really useful when a single question may rely on multiple sub questions.

**How it works:**
1. Receive the original user question.
2. Generate multiple alternative phrasings using an LLM.
3. Perform retrieval for each generated query.
4. Combine the retrieved documents.
5. Remove duplicate documents to get a unique collection of results.

**Example:**
Original question: "How does machine learning work?"
Generated queries:
- What are the basic principles of machine learning?
- How do machine learning algorithms learn from data?
- What is the process of training a machine learning model?

Each query can retrieve different relevant documents, improving the chances of finding useful information.

## Step-Back Questions

Step-back prompting uses an LLM to convert a specific question into a broader question about the underlying concept.

Instead of directly searching for a detailed question, the system first asks a more general question to retrieve useful background information.

**Example:**
Original question: "Why does increasing the learning rate make my neural network training unstable?"
Step-back question: "How does the learning rate affect neural network training and optimization?"

Both questions can be used for retrieval, and their results can be combined to provide the LLM with specific and general context.

## RAG-Fusion

RAG-Fusion extends Multi-Query Retrieval by using Reciprocal Rank Fusion (RRF) to combine and reorder results from multiple retrieval lists.

**How it works:**
1. Generate multiple search queries from the original question.
2. Retrieve documents separately for each query.
3. Combine the ranked result lists using Reciprocal Rank Fusion.
4. Rank documents based on their combined scores.
5. Pass the highest-ranked documents to the LLM for answer generation.

### Reciprocal Rank Fusion (RRF)

RRF combines multiple ranked lists by calculating a score for each document based on its position in each list.

Formula:
\[
RRF(d) = \sum_{r \in R} \frac{1}{k + rank_r(d)}
\]

Where:
- `d`: Retrieved document.
- `R`: Collection of ranked result lists.
- `rank_r(d)`: Position of the document in a particular ranked list.
- `k`: A constant used to reduce the influence of lower-ranked positions.

Documents appearing near the top of multiple lists receive higher combined scores and are ranked higher.

## Generating focused queries with structured output

Instead of asking an LLM to return multiple queries as plain text, structured output can be used to generate queries in a predefined format. This makes the output easier to access and process programmatically.

**Example:**
```python
from pydantic import BaseModel, Field
class SearchQueries(BaseModel):
    queries: list[str] = Field(
        description="Focused search queries generated from the user question."
    )
query_model = model.with_structured_output(SearchQueries)
result = query_model.invoke("Generate focused search queries for: How does RAG work?")
for query in result.queries:
    print(query)
```

The model returns the generated queries in a structured format, allowing each query to be passed to a retriever separately.

---

*Notes | Day 48*