from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

document = PyPDFLoader("book.pdf").load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=30,
    add_start_index=True
)
chunks = splitter.split_documents(document)
print(f"Number of chunks: {len(chunks)}\n")
print(f"Chunks:\n{chunks[:3]}\n")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
)
chunks = splitter.split_documents(document)
print(f"Number of chunks: {len(chunks)}\n")
print(f"Chunks:\n{chunks[:3]}\n")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=400,
)
chunks = splitter.split_documents(document)
print(f"Number of chunks: {len(chunks)}\n")
print(f"Chunks:\n{chunks[:3]}\n")