# Embeddings and How to Choose a Model

## Embedding Model

Embedding models transform raw text—such as a sentence, paragraph, or tweet—into a fixed-length vector of numbers that captures its semantic meaning. These vectors allow machines to compare and search text based on meaning rather than exact words. In practice, this means that texts with similar ideas are placed close together in the vector space.

### How it works

- **Vectorization:** The model encodes each input string as a high-dimensional vector.
- **Similarity scoring:** Vectors are compared using mathematical metrics to measure how closely related the underlying texts are.

#### Similarity metrics

Several metrics are commonly used to compare embeddings:
1. **Cosine similarity:** measures the angle between two vectors.
2. **Euclidean distance:** measures the straight-line distance between points.
3. **Dot product:** measures how much one vector projects onto another.

### Embedding

Each chunk is passed through an embedding model, which converts the text into a numerical vector representation called an embedding. These vectors capture the semantic meaning of the text.

## MTEB (Massive Text Embedding Benchmark) Leaderboard

MTEB is a test that compares different text embedding models to see how well they work. Text embeddings are ways to turn sentences or paragraphs into numbers that computers can understand. Different models create these embeddings but they don’t all do it equally well.

MTEB is needed because it provides a standardized, comprehensive way to evaluate text embedding models across many diverse tasks and datasets.

Tasks included in MTEB:
- Bitext Mining: Finding matching sentences in two languages.
- Classification: Sorting texts into categories.
- Clustering: Grouping similar texts.
- Pair Classification: Deciding if two texts are similar.
- Reranking: Ordering texts based on relevance.
- Retrieval: Finding relevant documents for a query.
- Semantic Textual Similarity (STS): Measuring how similar two sentences are.
- Summarization: Checking how well machine summaries match human ones.

## Factors to Weigh

When choosing an embedding model, consider the following factors:

1. Quality (Retrieval Accuracy): The model should retrieve relevant documents for a given query.
- Check the [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard) and filter by the Retrieval task.
- Consider the language and type of retrieval task relevant to your application.
- Test shortlisted models using your own documents and a fixed set of questions.
- Compare retrieval performance using metrics such as Recall@K and MRR.
A high leaderboard score does not guarantee the best performance on your own dataset.

2. Vector Size (Dimensions): Vector size refers to the number of numerical values in an embedding.
- Smaller dimensions require less storage space and computational resources.
- Larger dimensions generally provide more capacity to represent information but require more storage and query computation.
- Choose dimensions based on the required retrieval quality and available resources.
For example, a model producing 384-dimensional vectors requires less storage than one producing 1536-dimensional vectors.

3. Maximum Input Length (Context Window): This refers to the maximum number of tokens an embedding model can process in a single input.
- Traditional embedding models may support around 512 tokens.
- Newer models can support several thousand tokens.
- Choose a model that can handle your expected chunk size without truncating important content.
For example, if your document chunks are long, a model with a larger input limit may be more suitable.

4. Language: Choose a model based on the languages present in your documents and queries.
- Some models are optimized for English.
- Multilingual models support multiple languages.
- For multilingual applications, check how well the model performs across your specific languages.
A model with strong English retrieval performance may not perform equally well for other languages.

5. License: Check the model's license before using it in your application.
- Open-source models may use licenses such as Apache 2.0 or MIT.
- Some models have restrictions on commercial usage or redistribution.
- Always review the model's license and usage conditions before deploying it.

6. Hosted vs. Local: Embedding models can be accessed through hosted APIs or run locally.
**Hosted Models:**
- Accessed through an API.
- No need to manage model infrastructure.
- Usually involve API usage costs and network latency.
- Document data is sent to an external provider, so privacy requirements must be considered.
**Local Models:**
- Run on your own machine or server.
- No per-request API charges.
- Provide greater control over data privacy.
- Require local computational resources such as CPU or GPU.
Choose based on your budget, privacy requirements, infrastructure, and expected workload.

## Understanding embeddings and similarity

Cosine similarity is commonly used to compare two embedding vectors. It measures the cosine of the angle between them.

- A score closer to **1** indicates that the vectors point in a similar direction.
- A score closer to **0** indicates little directional similarity.
- A score closer to **-1** indicates opposite directions.

For semantic search, a higher cosine similarity score generally indicates a more relevant match. However, similarity scores are not guaranteed to represent the actual relevance of a result.

### Testing models on your own data

Before selecting a model, evaluate the shortlisted models using your actual documents and expected queries.

- Prepare a fixed set of representative questions.
- Identify the relevant document or chunk for each question.
- Generate embeddings and retrieve the top matching chunks.
- Compare whether the correct and relevant chunks appear in the results.
- Use retrieval metrics such as Recall@K or MRR to compare performance.

Choose the model that performs best on your use case, rather than relying only on its overall leaderboard ranking.

## Query and Document prefixes

Some embedding models require different prefixes or instructions when encoding queries and documents.

For example, a model may expect:
- **Query:** `query: What is machine learning?`
- **Document:** `passage: Machine learning is a branch of AI...`

These prefixes help the model understand whether the input is a search query or a document. The required prefixes depend on the model. Always check its documentation and follow its expected input format. Some libraries, such as Sentence Transformers, provide `encode_query()` and `encode_document()` methods to apply model-specific query and document settings when available.

---

*Notes | Day 44*