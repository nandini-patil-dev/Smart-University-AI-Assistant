
# Smart University AI Assistant 🎓

An AI-powered university PDF chatbot built using **Retrieval-Augmented Generation (RAG)**. Students can upload academic PDF documents and ask questions to receive context-aware answers based on the uploaded content.

## 🚀 Features

- Upload and process university PDF documents.
- Extract text and split documents into smaller chunks.
- Generate text embeddings using Nomic Embed Text.
- Store and retrieve document embeddings using ChromaDB.
- Perform semantic search and BM25 keyword search.
- Combine search results using Reciprocal Rank Fusion (RRF).
- Generate context-aware answers using Llama 3.2.
- Support conversation history and follow-up questions.
- Provide source and page references.
- Evaluate RAG performance using RAGAS.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** Llama 3.2
- **Embedding Model:** Nomic Embed Text
- **LLM Runtime:** Ollama
- **Vector Database:** ChromaDB
- **Retrieval:** Semantic Search, BM25, Hybrid Search
- **RAG Evaluation:** RAGAS
- **PDF Processing:** PyPDF

## 🏗️ Project Architecture

1. Upload a university PDF.
2. Extract text using PyPDF.
3. Split extracted text into chunks using Recursive Character Text Splitting.
4. Generate embeddings using Nomic Embed Text.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks using semantic search and BM25.
7. Combine retrieval results using Reciprocal Rank Fusion.
8. Pass retrieved context to Llama 3.2.
9. Generate answers with source references.

## 📂 Project Structure

```text
Smart-University-AI-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── prepare_ragas_data.py
│
├── src/
│   ├── document_loader.py
│   ├── text_chunker.py
│   ├── ollama_client.py
│   ├── vector_store.py
│   ├── hybrid_search.py
│   └── rag_pipeline.py
│
└── screenshots/
    └── app.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/smart-university-ai-assistant.git
```

### 2. Navigate to the project folder

```bash
cd smart-university-ai-assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama

Download Ollama from:

https://ollama.com/download

Pull the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Make sure Ollama is running locally.

### 7. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 📊 RAG Evaluation

RAGAS is used to evaluate the quality of the RAG application.

Evaluation metrics:

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

The evaluation dataset contains questions, generated answers, retrieved contexts and reference answers.

## 🔮 Future Improvements

- Improve retrieval using reranking.
- Add document management features.
- Improve the chatbot interface.
- Expand the evaluation dataset.
- Deploy the application for public access.

## 👩‍💻 Author

**Nandini Patil**

GitHub: https://github.com/nandini-patil-dev

# Smart University AI Assistant 🎓

An AI-powered university PDF chatbot built using **Retrieval-Augmented Generation (RAG)**. Students can upload academic PDF documents and ask questions to receive context-aware answers based on the uploaded content.

## 🚀 Features

- Upload and process university PDF documents.
- Extract text and split documents into smaller chunks.
- Generate text embeddings using Nomic Embed Text.
- Store and retrieve document embeddings using ChromaDB.
- Perform semantic search and BM25 keyword search.
- Combine search results using Reciprocal Rank Fusion (RRF).
- Generate context-aware answers using Llama 3.2.
- Support conversation history and follow-up questions.
- Provide source and page references.
- Evaluate RAG performance using RAGAS.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** Llama 3.2
- **Embedding Model:** Nomic Embed Text
- **LLM Runtime:** Ollama
- **Vector Database:** ChromaDB
- **Retrieval:** Semantic Search, BM25, Hybrid Search
- **RAG Evaluation:** RAGAS
- **PDF Processing:** PyPDF

## 🏗️ Project Architecture

1. Upload a university PDF.
2. Extract text using PyPDF.
3. Split extracted text into chunks using Recursive Character Text Splitting.
4. Generate embeddings using Nomic Embed Text.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks using semantic search and BM25.
7. Combine retrieval results using Reciprocal Rank Fusion.
8. Pass retrieved context to Llama 3.2.
9. Generate answers with source references.

## 📂 Project Structure

```text
Smart-University-AI-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── prepare_ragas_data.py
│
├── src/
│   ├── document_loader.py
│   ├── text_chunker.py
│   ├── ollama_client.py
│   ├── vector_store.py
│   ├── hybrid_search.py
│   └── rag_pipeline.py
│
└── screenshots/
    └── app.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/smart-university-ai-assistant.git
```

### 2. Navigate to the project folder

```bash
cd smart-university-ai-assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama

Download Ollama from:

https://ollama.com/download

Pull the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Make sure Ollama is running locally.

### 7. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 📊 RAG Evaluation

RAGAS is used to evaluate the quality of the RAG application.

Evaluation metrics:

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

The evaluation dataset contains questions, generated answers, retrieved contexts and reference answers.

## 🔮 Future Improvements

- Improve retrieval using reranking.
- Add document management features.
- Improve the chatbot interface.
- Expand the evaluation dataset.
- Deploy the application for public access.

## 👩‍💻 Author

**Nandini Patil**

GitHub: https://github.com/nandini-patil-dev
