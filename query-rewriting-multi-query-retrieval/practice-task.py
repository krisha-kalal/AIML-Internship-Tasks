from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings
from pydantic import BaseModel

docs = [
    "To reset your password, go to Settings then, Security then, Reset.",
    "Refunds are processed within 5 business days.",
    "Two-factor authentication requires an authenticator app.",
]
vectorstore = Chroma.from_texts(docs, HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"))
retriever = vectorstore.as_retriever(search_kwargs={"k":1})

test_set = [
    {"question": "I forgot my login credentials", "expected": docs[0]},
    {"question": "When do I get my money back?", "expected": docs[1]},
]

class Phrasings(BaseModel):
    queries: list[str]

prompt = ChatPromptTemplate.from_template(
    "Generate 3 distinct alternate phrasings of this question for vector"
    " search:\n{question}"
)
llm = ChatOllama(model="llama3.2")
chain = prompt | llm.with_structured_output(Phrasings)
single_hits, multi_hits = 0, 0

for i in test_set:
    question = i["question"]
    expected = i["expected"]
    single_docs = retriever.invoke(question)
    if any(expected in doc.page_content for doc in single_docs):
        single_hits += 1
    response = chain.invoke({"question": question})
    queries = [question] + response.queries[:3]
    unique_chunks = set()
    for j in queries:
        results = retriever.invoke(j)
        for k in results:
            unique_chunks.add(k.page_content)
    if any(expected in chunk for chunk in unique_chunks):
        multi_hits += 1

print(f"Single Query Hit Rate: {single_hits/len(test_set)}")
print(f"Multi-Query Hit Rate:  {multi_hits/len(test_set)}")