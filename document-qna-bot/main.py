from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

def rag_backend():
    pdf = PyPDFLoader("The-Indian-Contract-Act-1872.pdf").load()
    webpage = WebBaseLoader(
        web_paths=["https://en.wikipedia.org/wiki/Machine_learning"]
    ).load()
    documents = pdf + webpage

    splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=300)
    chunks = splitter.split_documents(documents)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    if os.path.exists("./chroma_db"):
        vectorstore = Chroma(
            persist_directory="./chroma_db", embedding_function=embeddings
        )
    else:
        vectorstore = Chroma.from_documents(
            chunks, embeddings, persist_directory="./chroma_db"
        )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    model = init_chat_model(
        model="openai/gpt-oss-120b",
        model_provider="groq",
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = ChatPromptTemplate.from_template(
        """Answer the question using only the provided context.
        If the answer is not available in the context, say "I don't know".
        Context: {context}
        Question: {question}
        Include the source file or URL and page number when available.
        Don't add source file or URL or any citations if the answer is "I don't know"."""
    )

    def format_docs(docs):
        return "\n\n".join(
            f"Source: {i.metadata.get('source', 'Unknown source')}, "
            f"Page: {i.metadata['page'] + 1 if 'page' in i.metadata else 'N/A'}\n"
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
    return rag_chain, retriever

def ask_question(question, rag_chain, retriever):
    source_docs = retriever.invoke(question)
    answer = rag_chain.invoke(question)
    sources = [
        {
            "source": i.metadata.get("source", "Unknown source"),
            "page": i.metadata["page"] + 1
            if "page" in i.metadata else None
        }
        for i in source_docs
    ]
    return answer, sources