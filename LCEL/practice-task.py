from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableLambda

model = ChatOllama(model="llama3.2", temperature=0)
prompt = PromptTemplate.from_template(
    "Explain the following text in simple words:\n{text}"
)
chain = prompt | model | StrOutputParser()
response = chain.invoke({"text": "Machine learning allows computers to learn from data."})
print(response)

summary_prompt = PromptTemplate.from_template(
    "Summarize the following text in 2-3 lines:\n{text}"
)
keyword_prompt = PromptTemplate.from_template(
    "Extract the important keywords from this text as a list:\n{text}"
)
parallel_chain = RunnableParallel(
    summary=summary_prompt | model | StrOutputParser(),
    keywords=keyword_prompt | model | StrOutputParser()
)
response = parallel_chain.invoke({
    "text": "Artificial intelligence enables machines to perform tasks that usually require human intelligence. Machine learning is a part of AI that learns patterns from data."
})
print(response)

def clean_text(text):
    return text.strip().replace("\n", " ")
clean = RunnableLambda(clean_text) | parallel_chain
response = clean.invoke(
    "  Artificial intelligence helps machines perform human-like tasks.\nMachine learning learns from data.  "
)
print(response)