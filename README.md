# 📄 RAG Document Chatbot Agent

An AI-powered document chatbot that allows users to upload PDF documents, ask questions about their content, and receive context-aware answers using Retrieval-Augmented Generation (RAG).

The project is designed with two specialized agents:

1. **Document QA Agent** – Retrieves relevant information from uploaded PDF documents and generates answers based on the retrieved context.
2. **Answer Validation Agent** – Evaluates whether a generated answer is factually supported by the uploaded document.

---

## 🚀 Project Overview

Traditional LLMs can generate answers using their pre-trained knowledge, which may result in hallucinations or unsupported information.

This project addresses that problem by implementing a Retrieval-Augmented Generation (RAG) architecture.

Instead of relying only on the LLM's internal knowledge, the system retrieves relevant document chunks from a vector database and provides them as context to the LLM.

The answer-validation component adds another layer of reliability by checking whether the generated response is supported by the source document.

## ✨ Key Features

- 📁 **PDF Upload:** Upload PDF documents directly through the Streamlit interface.
- 💬 **Document-Based Chat:** Ask questions about the uploaded documents.
- 🧠 **Semantic Search:** Retrieve relevant document chunks using vector embeddings.
- 🔍 **MMR Retrieval:** Retrieve relevant and diverse chunks using Maximal Marginal Relevance.
- 🤖 **AI-Powered Responses:** Generate context-aware answers using an LLM.
- ✅ **Answer Validation:** Check whether generated answers are supported by the source document.
- 💾 **Vector Database Persistence:** Store document embeddings using ChromaDB.
- 📚 **Conversational Interface:** Maintain chat history using Streamlit session state.

## 🏗️ System Architecture

The project follows a Retrieval-Augmented Generation architecture.

### 1. Document Ingestion Pipeline

When a user uploads a PDF:

1. The PDF is loaded using `PyPDFLoader`.
2. The extracted document content is divided into smaller chunks using `RecursiveCharacterTextSplitter`.
3. Each chunk is converted into a numerical vector using an embedding model.
4. The embeddings and associated document data are stored in ChromaDB.

### 2. Document Question-Answering Pipeline

When a user asks a question:

1. The user's question is converted into an embedding.
2. ChromaDB searches for semantically relevant document chunks.
3. The retriever returns the most relevant context.
4. The retrieved context and user question are passed to the LLM.
5. The LLM generates an answer based on the provided document context.

### 3. Answer Validation Pipeline

The validation agent is designed to:

1. Receive the generated answer and original question.
2. Retrieve or access the relevant source-document context.
3. Compare the answer against the evidence in the document.
4. Identify unsupported claims or hallucinations.
5. Return a structured validation result.

Example validation output:

```json
{
  "is_valid": false,
  "confidence": 0.82,
  "reason": "The answer contains information not supported by the document.",
  "unsupported_claims": [
    "The document does not mention the claimed date."
  ]
}
```

*Note: The validation pipeline is part of the intended project architecture and should be marked as implemented only once it has been integrated and tested.*

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| LangChain | LLM orchestration and RAG pipeline |
| OpenAI LLM | Answer generation |
| OpenAI Embeddings | Text-to-vector conversion |
| ChromaDB | Vector database |
| PyPDFLoader | PDF document extraction |
| RecursiveCharacterTextSplitter | Document chunking |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
RAG-Document-Chatbot-Agent/
│
├── app.py
│
├── process_app.py
│
├── embedding_vectordb_app.py
│
├── .env
│
├── .gitignore
│
├── requirements.txt
│
└── README.md
```

| File | Responsibility |
|---|---|
| `app.py` | Streamlit UI and chatbot workflow |
| `process_app.py` | PDF loading, chunking, prompt creation, and LLM invocation |
| `embedding_vectordb_app.py` | Embedding generation, ChromaDB storage, and retrieval |
| `.env` | Stores API credentials |
| `requirements.txt` | Project dependencies |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd RAG-Document-Chatbot-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never expose your API key or commit your `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 RAG Workflow

```text
              PDF Upload
                  |
                  v
             PDF Loader
                  |
                  v
           Document Chunking
                  |
                  v
           Embedding Model
                  |
                  v
             ChromaDB
                  |
                  |
          User Question
                  |
                  v
          Query Embedding
                  |
                  v
          Semantic Retrieval
                  |
                  v
          Relevant Context
                  |
                  v
              LLM Agent
                  |
                  v
          Generated Answer
                  |
                  v
        Answer Validation Agent
                  |
                  v
          Validation Result
```

## 🧠 Important Concepts Used

- **Retrieval-Augmented Generation (RAG):** Combines information retrieval with LLM-based response generation.
- **Embeddings:** Numerical representations of text that capture semantic meaning.
- **Vector Database:** Stores and retrieves vector representations efficiently.
- **Semantic Search:** Finds information based on meaning rather than exact keyword matches.
- **MMR (Maximal Marginal Relevance):** Balances relevance and diversity during document retrieval.
- **Chunking:** Divides large documents into smaller text segments for efficient retrieval.
- **Prompt Engineering:** Structures instructions and context provided to the LLM.
- **Hallucination Detection:** Checks whether generated claims are supported by source information.

## 🔮 Future Improvements

- Implement the complete Answer Validation Agent.
- Add structured JSON output for validation results.
- Display source-document page references.
- Support multiple PDF uploads.
- Add conversation-aware retrieval.
- Implement document-level filtering.
- Add evaluation metrics for answer correctness and faithfulness.
- Deploy the application using Streamlit Community Cloud or another hosting platform.

## 🎯 Project Objective

The primary objective of this project is to understand and implement practical Generative AI concepts, including:

- Retrieval-Augmented Generation.
- Vector embeddings and semantic retrieval.
- LLM orchestration using LangChain.
- Multi-agent architecture.
- Document-grounded answer generation.
- LLM-based answer validation.

This project demonstrates how LLMs can be combined with external knowledge sources to build more reliable, context-aware AI applications.

---

**Built with Python, LangChain, Streamlit, OpenAI, and ChromaDB.**
