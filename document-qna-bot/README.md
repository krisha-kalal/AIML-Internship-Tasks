# Mini Project: Document Q&A Bot

A Retrieval-Augmented Generation (RAG) chatbot built with **LangChain**, **ChromaDB**, **Hugging Face**, **Groq**, **Streamlit**, and **LangSmith**. This application allows users to ask natural language questions about specific local documents and web pages through an interactive chat interface.

To prevent hallucinations, the bot is strictly grounded in the provided knowledge base—if an answer cannot be found in the source material, it explicitly responds with *"I don't know"*.

---

## Project Architecture

The project is cleanly separated into two distinct layers so that the AI logic and the user interface remain modular and easy to maintain:

* **`main.py` (Backend RAG Pipeline):** Handles data ingestion, text chunking, local vector embeddings, persistent vector storage, semantic retrieval, and LLM response generation.
* **`app.py` (Frontend Streamlit UI):** Provides a ChatGPT-style conversational interface that manages user sessions, caches the AI pipeline for fast responses, and displays answers alongside collapsible source citations.

---

## How `main.py` Works (RAG Pipeline)

The backend file encapsulates the entire Retrieval-Augmented Generation workflow into two core functions:

### 1. Document Loading & Splitting
* **Multi-Source Ingestion:** Combines data from a local PDF document (*The Indian Contract Act, 1872*) and a live Wikipedia webpage (*Machine Learning*) into a unified list of documents.
* **Recursive Chunking:** Splits the loaded text into smaller, manageable segments of 2,000 characters with a 300-character overlap. This ensures each chunk fits comfortably within the language model's context window while preserving sentence continuity across chunk boundaries.

### 2. Local Embeddings & Persistent Vector Store
* **Vectorization:** Uses a local Hugging Face embedding model (`all-MiniLM-L6-v2`) to convert text chunks into dense numerical vectors that capture semantic meaning.
* **Persistent Storage:** Uses a local `./chroma_db` directory to store document embeddings. The database is loaded if it already exists; otherwise, the documents are embedded and stored locally to avoid redundant processing on future runs.
* **Semantic Retriever:** Configures ChromaDB as a retriever that fetches the top 4 most relevant document chunks for any user query.

### 3. Guardrailed Prompting & LCEL Chain
* **Strict Grounding:** Uses a structured prompt template instructing the model (`openai/gpt-oss-120b` via Groq) to answer questions *solely* from the retrieved context. If the information is missing, it outputs *"I don't know"*.
* **LangChain Expression Language (LCEL):** Connects the retriever, document formatter, user question, prompt template, LLM, and output parser into a single seamless pipeline.
* **Query Execution (`ask_question`):** Takes a user's question, invokes the retriever and RAG chain, extracts source metadata (source file or URL, plus 1-indexed PDF page numbers), and returns both the final answer and structured source references.

### 4. LangSmith Tracing & Monitoring
* **Automatic Tracing:** Integrates LangSmith with LangChain using environment variables to automatically capture RAG pipeline executions.
* **Project Tracking:** Uses the `LANGSMITH_PROJECT` variable to organize chatbot traces under the `Document-QA-Bot` project.
* **Execution Visibility:** Records chain runs, including retriever operations, prompt inputs, model calls, and generated outputs, making it easier to inspect and debug the RAG workflow.
* **Trace Inspection:** Allows individual runs to be viewed in the LangSmith dashboard to understand how questions are processed and answers are generated.

---

## How `app.py` Works (Streamlit UI)

Because Streamlit re-executes the entire script from top to bottom on every user interaction, the frontend uses caching and session state to deliver a smooth, stateful experience:

### 1. Pipeline Resource Caching
* Uses Streamlit's resource caching (`@st.cache_resource`) around the backend initialization function.
* Ensures the embedding model, document processing, and ChromaDB connection are loaded into memory only once when the app starts, rather than reloading on every message.

### 2. Conversational Session State
* Maintains a persistent `messages` list inside `st.session_state` to store the ongoing conversation history across script reruns.
* Re-renders all past user and assistant messages using native chat bubbles on each interaction so the full conversation remains visible on screen.

### 3. Interactive Query & Citation Display
* **Chat Input:** Renders a pinned chat input bar at the bottom of the interface where users can submit questions.
* **Loading Feedback:** Displays a visual loading spinner while the backend retrieves context and waits for the Groq LLM to generate a response.
* **Collapsible Sources:** Attaches an expandable *"View Sources"* dropdown beneath assistant responses, displaying the origin file or URL and page number when available.

---

## Setup & Usage

1. **Install Dependencies:** Install the required packages, including LangChain integrations, Streamlit, and LangSmith.
2. **Environment Variables:** Create a `.env` file in the project root.
3. **Project Files:** Ensure `main.py`, `app.py`, and your target PDF file are placed in the same working directory.
4. **Launch the App:** Start the Streamlit server from your terminal by running:
5. **View Traces:** Open the LangSmith dashboard and select the `Document-QA-Bot` project to inspect the recorded runs and execution traces.

**Note:** Keep API keys in `.env` and add `.env` to `.gitignore`. Never commit API keys to GitHub.

---

*Notes | Day 47*