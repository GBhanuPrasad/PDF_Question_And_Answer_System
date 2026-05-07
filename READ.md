# 📄 PDF QA System (RAG-based)

## 🚀 Overview
This project is a Retrieval-Augmented Generation (RAG) based PDF Question Answering system.  
Users can upload a PDF and ask questions, and the system retrieves relevant content and generates accurate answers.

## 🧠 Features
- PDF upload and parsing
- Semantic search using embeddings
- FAISS vector database
- LLM-powered answers (LLaMA3 via Groq)
- Streamlit UI

## 🏗️ Architecture
PDF → Text Extraction → Chunking → Embeddings → FAISS → Retrieval → LLM → Answer

## ⚙️ Setup

bash git clone <repo> cd pdf-qa-system pip install -r requirements.txt 

Create .env file:

GROQ_API_KEY=your_key

Run the app:

bash streamlit run app/main.py 

## 📌 Future Improvements
- Add chat memory
- Highlight PDF sources
- Multi-document support
- Agentic workflow (PDF + Web search)

## 👨‍💻 Author
Your