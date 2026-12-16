from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

document = PyPDFLoader("The-Indian-Contract-Act-1872.pdf").load()

splitter = RecursiveCharacterTextSplitter(chunk_size=1800, chunk_overlap=300)
chunks = splitter.split_documents(document)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever()

model = ChatOllama(model="llama3.2", temperature=0)

prompt = ChatPromptTemplate.from_template(
    """You are a legal expert. Answer the question using only the provided context.
    If you cannot find the answer in the context, say "I don't know".
    Context: {context}
    Question: {question}
    Include the source file and page number in your answer."""
)

def format_docs(docs):
    return "\n\n".join(
        f"Source: {i.metadata['source']}, Page: {i.metadata['page'] + 1}\n"
        f"{i.page_content}"
        for i in docs
    )

rag_chain = (
    {
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough()
    }
    | prompt | model | StrOutputParser()
)

question = "What is the definition of a contract under the Indian Contract Act, 1872?"
source_docs = retriever.invoke(question)
answer = rag_chain.invoke(question)

sources = [
    {
        "source_file": i.metadata["source"],
        "source_page": i.metadata["page"] + 1
    }
    for i in source_docs
]

result = {"answer": answer, "sources": sources}
print("Answer:", result["answer"])
print("Sources:", result["sources"])