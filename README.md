# 🔐 RBAC-RAG Chatbot

* A **secure enterprise internal chatbot**
* Combines **Role-Based Access Control (RBAC)** with **Retrieval Augmented Generation (RAG)**
* Ensures users access **only authorized information**
* Built for organizations handling **sensitive departmental data**

---

# 🌟 Project Vision

* To build a **trustworthy AI assistant** for internal company use
* To prevent **data leakage** and **hallucinations**
* To enforce **strict role-based access control**
* To generate responses **only from permitted documents**

---

# 🚀 Key Highlights

* Role-based authentication (JWT)
* RBAC enforced **before retrieval**
* Semantic search over internal documents
* LLM responses grounded strictly in authorized data
* Source attribution and confidence scoring
* Production-ready architecture

---

# 🔄 End-to-End System Flow

* Internal documents collected by department
* Text cleaned and normalized
* Documents chunked into meaningful segments
* Each chunk tagged with allowed roles
* Chunks converted into vector embeddings
* User logs in with role-based credentials
* Semantic search retrieves relevant chunks
* RBAC filtering removes unauthorized data
* Authorized context sent to LLM (RAG)
* Secure, role-aware response generated

---

# 🧠 Why RBAC + RAG?

* Traditional chatbots ignore user permissions
* This can expose confidential data
* This project:
  * Enforces RBAC at retrieval time
  * Prevents unauthorized context from reaching the LLM
  * Eliminates hallucination risks
  * Ensures compliance and trust

---

# 🏗️ System Architecture

* Document Layer
  * Internal company documents

* Preprocessing Layer
  * Cleaning
  * Chunking
  * Metadata tagging

* Embedding Layer
  * Sentence-Transformers (MiniLM)

* Vector Database
  * Chroma / Qdrant

* Access Control Layer
  * Role-based filtering

* LLM Layer
  * RAG-powered response generation
  User
│
│ Login (JWT)
▼
Streamlit Frontend
│
│ Authenticated Request
▼
FastAPI Backend
│
│ RBAC Enforcement
▼
Semantic Search (Vector DB)
│
│ Authorized Chunks Only
▼
RAG Pipeline (LLM)
│
User
│
│ Login (JWT)
▼
Streamlit Frontend
│
│ Authenticated Request
▼
FastAPI Backend
│
│ RBAC Enforcement
▼
Semantic Search (Vector DB)
│
│ Authorized Chunks Only
▼
RAG Pipeline (LLM)

---

# 📁 Data Preparation & RBAC Mapping

## Objective

* Prepare documents for semantic search
* Enforce role-level access permissions

## Completed Tasks

* Explored all markdown and CSV documents
* Organized data by departments
* Cleaned and normalized text
* Chunked documents into 300–512 token segments
* Created role-to-document mapping
* Added RBAC metadata to each chunk

## Outputs

* docs_repo/
* preprocessing/
* processed/
  * chunks.jsonl
  * chunks_tagged.jsonl
  * qa_summary.json
* mappings/
  * role_document_mapping.yaml

---

# 🔍 Semantic Search with RBAC

## What Happens During Search

* User query is embedded
* Semantic similarity search is performed
* Results are filtered by role permissions
* Unauthorized chunks are discarded
* Only allowed context reaches the LLM

## RBAC Rules

* Each chunk defines allowed roles
* Higher roles inherit lower-level access
* No role bypasses permissions
* No unauthorized response is generated

---

# 🔐 Security Best Practices

* JWT-based authentication
* Password hashing using bcrypt
* Secrets stored in environment variables
* `.env` excluded from GitHub
* Vector DB files not committed
* No hard-coded credentials

---

# 🛠️ Tech Stack

* Python
* FastAPI
* Streamlit
* JWT Authentication
* Sentence-Transformers (MiniLM)
* Chroma / Qdrant
* Hugging Face / OpenRouter LLMs
* SQLite

---

# 📈 Project Status

## Implemented

* Document preprocessing
* Vector database creation
* RBAC-based semantic search
* RAG pipeline
* JWT authentication
* Streamlit frontend
* Source attribution & confidence scoring

## Planned Enhancements

* Audit logging
* Performance benchmarking
* Cloud deployment
* Monitoring and alerts

---

# ▶️ How to Run

* Install dependencies
* Preprocess documents
* Generate embeddings
* Start FastAPI backend
* Run Streamlit frontend

---

# 🎯 Why This Project Stands Out

* Real-world enterprise use case
* Strong security focus
* Clean RBAC enforcement
* Modern RAG architecture
* Interview and resume ready

---

# 👤 Author

* **Venkata Harika**


---

# ⚠️ Note

* This repository intentionally excludes secrets and sensitive credentials
