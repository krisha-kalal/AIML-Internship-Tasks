from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

docs = [
    "Person: Aarav Sharma. He works as a software engineer.",
    "Person: Priya Patel. She works as a product designer.",
    "Person: Rohan Verma. He works as a data analyst."
]

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = Chroma.from_texts(docs, embeddings)
vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

bm25_retriever = BM25Retriever.from_texts(docs)
bm25_retriever.k = 2

combined_retriever = EnsembleRetriever(
    retrievers=[vector_retriever, bm25_retriever], weights=[0.5, 0.5]
)

query = "Priya Patel"

print("\nVector Search:")
vector_results = vector_retriever.invoke(query)
for doc in vector_results:
    print(doc.page_content)

print("\nBM25 Search:")
bm25_results = bm25_retriever.invoke(query)
for doc in bm25_results:
    print(doc.page_content)

print("\nCombined Search:")
combined_results = combined_retriever.invoke(query)
for doc in combined_results:
    print(doc.page_content)