import streamlit as st
from main import rag_backend, ask_question

st.set_page_config(page_title="Document Q&A Bot")
st.title("Document Q&A Bot")
st.write("Ask questions about the Indian Contract Act and Machine Learning.")

@st.cache_resource
def load_bot():
    return rag_backend()

rag_chain, retriever = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if "sources" in message:
            with st.expander("View Sources"):
                for source in message["sources"]:
                    st.write(source["source"])

                    if source["page"] is not None:
                        st.write(f"Page: {source['page']}")

question = st.chat_input("Ask your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Finding your answer..."):

            answer, sources = ask_question(
                question,
                rag_chain,
                retriever
            )

        st.write(answer)

        with st.expander("View Sources"):
            for source in sources:
                st.write(source["source"])

                if source["page"] is not None:
                    st.write(f"Page: {source['page']}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })