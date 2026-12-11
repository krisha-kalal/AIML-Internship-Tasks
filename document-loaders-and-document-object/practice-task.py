from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader

webpage = WebBaseLoader(
    web_paths=["https://docs.langchain.com/oss/python/deepagents/rag.md"]
).load()
print(f"Number of documents in webpage: {len(webpage)}\n")
print(f"First 200 characters of webpage: {webpage[0].page_content[:200]}\n")
webpage[0].metadata["topic"] = "rag"
print(f"Metadata of webpage: {webpage[0].metadata}\n")

pdf = PyPDFLoader("book.pdf").load()
print(f"Number of documents in pdf: {len(pdf)}\n")
print(f"First 200 characters of pdf: {pdf[0].page_content[:200]}\n")
pdf[0].metadata["topic"] = "fictional_book"
print(f"Metadata of pdf: {pdf[0].metadata}\n")