from langchain_huggingface import HuggingFaceEmbeddings, HuggingFaceEndpointEmbeddings
import os
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

sentences = [
    "Python is a programming language.",
    "Machine learning helps computers learn from data.",
    "I enjoy eating pizza.",
    "Deep learning uses neural networks.",
    "The weather is sunny today."
]

query = "What is machine learning?"

local_embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectors = local_embeddings.embed_documents(sentences)
query_vector = local_embeddings.embed_query(query)
scores = cosine_similarity([query_vector], vectors)[0]
print(len(query_vector), query_vector[:5])
print("Cosine Similarity Scores:")
for i, score in enumerate(scores):
    print(f"{sentences[i]}: {score}")

hosted_embeddings = HuggingFaceEndpointEmbeddings(model="sentence-transformers/all-mpnet-base-v2", huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"))
vectors = hosted_embeddings.embed_documents(sentences)
query_vector = hosted_embeddings.embed_query(query)
scores = cosine_similarity([query_vector], vectors)[0]
print(len(query_vector), query_vector[:5])
print("Cosine Similarity Scores:")
for i, score in enumerate(scores):
    print(f"{sentences[i]}: {score}")