from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

webpage = WebBaseLoader(web_paths=["https://docs.langchain.com/oss/python/deepagents/rag.md"]).load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
docs = text_splitter.split_documents(webpage)

questions = [
    "What is the purpose of the RAG framework in LangChain?",
    "How does the RAG framework handle document retrieval and generation?",
    "What are the key components of the RAG?",
    "What are the advantages of using the RAG?",
    "Give an example of the RAG framework in action."
]

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = Chroma.from_documents(documents=docs, embedding=embeddings)

for question in questions:
    print("\nQuestion:", question)
    for search_type in ["similarity", "mmr"]:
        for k in [2, 4, 8]:
            retriever = vector_store.as_retriever(
                search_type=search_type, search_kwargs={"k": k}
            )
            results = retriever.invoke(question)
            print(f"\n{search_type} and k={k}")
            for result in results:
                print(result.page_content[:200])