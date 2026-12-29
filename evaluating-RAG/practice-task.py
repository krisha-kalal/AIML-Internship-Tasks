from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from ragas.llms import llm_factory
from openai import AsyncOpenAI
from ragas.metrics.collections import Faithfulness
import os
from dotenv import load_dotenv
import instructor
import json

load_dotenv()

questions = [
    {"question":"What is a contract?", "expected_page":1},
    {"question":"What does the 'contract by disqualified persons' say?", "expected_page":35},
    {"question":"Explain invitation to offer in detail.", "expected_page":10},
    {"question":"Difference between Coercion and Undue Influence.", "expected_page":27},
    {"question":"Relationship between offer and acceptance.", "expected_page":12},
    {"question":"What is consideration?", "expected_page":19},
    {"question":"What is 'actual breach of contract' saying?", "expected_page":64},
    {"question":"Analyse the difference between fraud and misrepresentation.", "expected_page":29},
    {"question":"What is the effect of alteration?", "expected_page":59},
    {"question":"Who may perform a contract?", "expected_page":45},
    {"question":"What is unlawful object?", "expected_page":36},
    {"question":"What are quasi contracts?", "expected_page":71},
    {"question":"In which section range, a 'pledge' is defined?", "expected_page":87},
    {"question":"Explain 'Appropriation of Payments' in detail.", "expected_page":57},
    {"question":"What is a substituted agent? Explain with an example.", "expected_page":99},
]

persistent_directory = "chroma_db"
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

if os.path.exists(persistent_directory):
    db = Chroma(persist_directory=persistent_directory, embedding_function=embeddings)
else:
    pdf = PyPDFLoader("The-Indian-Contract-Act-1872.pdf").load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=100)
    chunks = splitter.split_documents(pdf)
    db = Chroma.from_documents(chunks, embeddings, persist_directory=persistent_directory)

retriever = db.as_retriever(search_kwargs={"k":3})
model = ChatOllama(model="llama3.2")

groq_base_url = "https://" + "api." + "groq.com" + "/openai/v1"
client = AsyncOpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url=groq_base_url)
llm = llm_factory(
    "openai/gpt-oss-120b",
    provider="openai",
    client=client,
    mode=instructor.Mode.MD_JSON,
    max_tokens=8192,
)
faithfulness_scorer = Faithfulness(llm=llm)

hits = 0
manual_right = 0
faithfulness = []
total = len(questions)

for i,j in enumerate(questions, start=1):
    q = j["question"]
    ep = j["expected_page"]
    retrieved_k = retriever.invoke(q)
    retrieved_pages = []
    retrieved_contexts = []
    for k in retrieved_k:
        retrieved_contexts.append(k.page_content)
        if "page" in k.metadata:
            retrieved_pages.append(k.metadata["page"]+1)
    is_hit = ep in retrieved_pages
    if is_hit:
        hits += 1

    context = "\n\n".join(retrieved_contexts)
    msgs = [SystemMessage(content=(
            "Answer the question using only the provided context from The Indian Contract Act, 1872. "
            "If the answer is not in the context, say 'I don't know'.")),
        HumanMessage(content=f"Context:\n{context}\n\nQuestion: {q}"),
    ]
    response = model.invoke(msgs).content

    print(f"Question {i}: {q}")
    print(f"Expected Page: {ep}\nRetrieved Pages: {retrieved_pages}\nHit: {is_hit}")
    print(f"Answer: {response}")
    grade = input("Mark answer (r=right, w=wrong):").strip().lower()
    if grade=="r":
        manual_right+=1
    ragas_result = faithfulness_scorer.score(
        user_input=q, response=response, retrieved_contexts=retrieved_contexts
    )
    score = float(ragas_result.value)
    faithfulness.append(score)
    print(f"Faithfulness score: {score}")

hit_rate = (hits/total)*100
manual_accuracy = (manual_right/total)*100
avg_faithfulness = sum(faithfulness)/total

print(f"Retrieval Hit Rate (k=3): {hit_rate}%")
print(f"Manual Accuracy: {manual_accuracy}%")
print(f"Average Faithfulness: {avg_faithfulness}")