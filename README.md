# 📄 AI Contract Analysis Chatbot

An AI-powered contract analysis application that allows users to upload PDF contracts, ask questions using natural language, identify potential risks, and generate reports using a local Large Language Model (LLM) with Retrieval-Augmented Generation (RAG).

## 🚀 Features

- Upload PDF contracts
- Chat with contracts using AI
- Risk analysis for contract clauses
- Generate PDF reports
- Runs completely offline using Ollama
- No API key required

## 🛠️ Tech Stack

- Python
- Streamlit
- Ollama
- TinyLlama
- FAISS
- pdfplumber
- ReportLab

## 📂 Project Structure

```
├── app.py
├── analyzer.py
├── risk_engine.py
├── pdf_report.py
├── test_model.py
├── requirements.txt
├── README.md
└── .env.example
```

## ⚙️ Installation

1. Clone the repository

```bash
git clone https://github.com/betagerikeerti06/KeertiBetageri.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Pull the TinyLlama model

```bash
ollama pull tinyllama
```

4. Run the application

```bash
streamlit run app.py
```

## 🎯 What I Learned

- Retrieval-Augmented Generation (RAG)
- Local LLM Integration
- FAISS Vector Database
- Streamlit Application Development
- PDF Processing
- Prompt Engineering

## 👨‍💻 Author

**Keerti Betageri**




