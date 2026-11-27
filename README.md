
# 🧠 NexaMind – AI-Powered Document Intelligence Platform

NexaMind is an AI-powered document intelligence platform that enables users to upload PDF documents, extract and process their content, and interact with document information through natural-language questions.

It combines Retrieval-Augmented Generation (RAG), semantic search, vector embeddings, and Large Language Models (LLMs) to make document analysis more interactive and accessible.

## 🚀 Key Features

- **PDF Document Upload:** Upload PDF documents through an interactive interface.
- **Text Extraction:** Extract text from PDF pages using PyPDF.
- **Document Chunking:** Split extracted text into smaller, manageable passages.
- **Page-Aware Processing:** Preserve page references for retrieved document content.
- **Semantic Search:** Retrieve relevant document passages using vector embeddings.
- **AI-Powered Question Answering:** Ask natural-language questions about uploaded documents.
- **Context-Aware Responses:** Generate answers using retrieved document passages.
- **Source References:** Display document source information and page references where available.
- **Resume Intelligence:** Explore technical skills, projects, internships, and resume content.
- **Interview Preparation:** Generate interview questions and practise explaining projects.

## 🏗️ System Architecture

NexaMind follows a Retrieval-Augmented Generation (RAG) workflow.

```text
                 USER
                   |
                   v
          Streamlit Frontend
                   |
                   v
             FastAPI Backend
                   |
          PDF Document Upload
                   |
                   v
             Text Extraction
                   |
                   v
             Text Chunking
                   |
             +-----+------+
             |            |
             v            v
        Embeddings    PostgreSQL
             |
             v
          ChromaDB
        Vector Storage
             |
             v
       Semantic Retrieval
             |
             v
        Relevant Context
             |
             v
         Gemini LLM
             |
             v
       Generated Answer
             |
             v
        User Interface
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | PostgreSQL |
| Vector Database | ChromaDB |
| AI Model | Google Gemini |
| Embeddings | Sentence Transformers |
| PDF Processing | PyPDF |
| ORM | SQLAlchemy |
| API Communication | REST API |
| Development Tools | VS Code, Git, GitHub |

## 📂 Project Structure

```text
NexaMind/
│
├── app/
│   ├── api/
│   │   └── documents.py
│   │
│   ├── core/
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   └── document.py
│   │
│   ├── services/
│   │   ├── document_service.py
│   │   ├── embedding_service.py
│   │   ├── vector_service.py
│   │   └── llm_service.py
│   │
│   └── main.py
│
├── tests/
│
├── uploads/
├── chroma_db/
│
├── frontend.py
├── .env.example
├── .gitignore
└── README.md
```

*Local runtime directories such as `uploads/`, `chroma_db/`, and `venv/` should remain excluded from Git.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shahira-Banu/NexaMind.git
cd NexaMind
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg python-dotenv python-multipart pypdf sentence-transformers chromadb google-genai streamlit requests
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql+psycopg://YOUR_DB_USER:YOUR_DB_PASSWORD@localhost:5432/nexamind_db

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Replace the placeholders with your own local database credentials and API key.

**Important:** Never upload `.env` or API keys to GitHub.

### 5. Start the FastAPI backend

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend.py
```

Frontend:

```text
http://localhost:8501
```

## 🔍 How NexaMind Works

### Document Processing

1. The user uploads a PDF document.
2. PyPDF extracts text from individual pages.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers generates vector embeddings.
5. Document metadata and chunk information are stored in PostgreSQL.
6. Chunks and embeddings are indexed in ChromaDB.

### Question Answering

1. The user submits a natural-language question.
2. NexaMind converts the question into an embedding.
3. ChromaDB retrieves relevant document passages.
4. Retrieved context is passed to Google Gemini.
5. Gemini generates a response using the supplied context.
6. The answer and available source references are returned to the interface.

## 💡 Example Use Cases

- Understanding lengthy PDF documents.
- Exploring technical skills in resumes.
- Preparing project explanations for interviews.
- Generating interview practice questions.
- Finding relevant information in uploaded documents.
- Learning technical concepts from document content.

## 🔐 Security Considerations

- API credentials are stored in local environment variables.
- `.env` files are excluded from version control.
- Uploaded documents are processed through the backend.
- Database credentials should never be committed to the repository.

## 📌 Current Project Status

**Current implementation:** Local application prototype.

Implemented functionality includes PDF upload, text extraction, chunking, embeddings, vector indexing, PostgreSQL storage, semantic retrieval, Gemini-based question answering, and a Streamlit interface.

Cloud deployment, multi-user authentication, persistent organization-wide analytics, and production-scale infrastructure are not yet implemented.

## 👩‍💻 Author

**Shahira Banu**

B.Tech – Computer Science and Engineering (Cyber Security)

GitHub: [Shahira-Banu](https://github.com/Shahira-Banu)

---

⭐ If you find this project interesting, feel free to explore the repository!
