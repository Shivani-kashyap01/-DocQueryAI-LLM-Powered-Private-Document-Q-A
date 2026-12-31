# DocQueryAI - LLM-Powered Private Document Q&A
(Local RAG-Based Document Intelligence Application)

DocQueryAI is a locally hosted document intelligence application that
enables users to interact with PDF documents through natural language
conversations. It combines Retrieval-Augmented Generation (RAG),
semantic search and locally hosted large language models to deliver
context-aware responses.

---

## Technology Stack

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-red?logo=streamlit)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black?logo=ollama)
![Llama](https://img.shields.io/badge/Model-Llama_3.2-purple)
![Docker](https://img.shields.io/badge/Deployment-Docker-blue?logo=docker)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 1. Project Overview

Traditional cloud-based AI assistants may require users to share
documents with external services. DocQueryAI provides an alternative
by processing documents and generating responses within the local
environment.

The application allows users to upload PDF files, ask questions
and explore relevant information without requiring paid API services.

### Key Objectives

- Maintain document privacy through local processing.
- Enable natural language interaction with PDF documents.
- Retrieve relevant information using semantic similarity.
- Generate context-grounded responses using local LLMs.
- Provide transparency through supporting source passages.

---

## 2. Core Capabilities

### Document Processing
- Supports single and multiple PDF uploads.
- Extracts text using available PDF parsing libraries.
- Divides document content into manageable text segments.

### Intelligent Retrieval
- Generates vector representations using MiniLM embeddings.
- Identifies relevant document passages through cosine similarity.
- Retrieves the three most relevant text segments for each query.

### Conversational AI
- Interactive question-and-answer interface.
- Conversation history within the active session.
- Response generation using Llama 3.2 through Ollama.
- Configurable local language model.

### Source Transparency
- Displays supporting passages alongside generated responses.
- Encourages context-based answers.
- Handles queries for which relevant information is unavailable.

### Local Deployment
- No external LLM API key required.
- Local embedding and language model inference.
- Docker-based deployment support.

---

## 3. System Architecture

The application follows a Retrieval-Augmented Generation pipeline.

```text
          PDF Documents
                |
                v
         Text Extraction
                |
                v
          Text Chunking
                |
                v
       Embedding Generation
                |
                v
        In-Memory Storage
                |
                |
User Query --> Query Embedding
                |
                v
        Similarity Matching
                |
                v
        Relevant Passages
                |
                v
       Local LLM via Ollama
                |
                v
       Response + Sources
```

### Processing Workflow

| Stage | Description |
|---|---|
| Document Ingestion | Extracts text from uploaded PDFs |
| Text Segmentation | Creates overlapping text chunks |
| Vectorization | Converts text into numerical embeddings |
| Query Processing | Generates an embedding for the user question |
| Retrieval | Selects the most relevant document passages |
| Generation | Produces a response using the local LLM |
| Source Display | Presents the retrieved supporting content |

---

## 4. Technical Implementation

- **Embedding Model:** all-MiniLM-L6-v2
- **Language Model:** Llama 3.2 (3B)
- **Inference Engine:** Ollama
- **Similarity Algorithm:** Cosine Similarity
- **Chunk Size:** 500 words
- **Chunk Overlap:** 50 words
- **Retrieved Passages:** Top 3
- **Storage:** In-memory session storage
- **Frontend:** Streamlit

The current implementation stores embeddings during the active
session without requiring a separate vector database.

---

## 5. Project Directory

```text
DocQueryAI/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
│
├── run_app.sh
├── run_docker.sh
├── setup.sh
├── setup_env.sh
│
├── pdf_inputs/
│
├── README.md
└── LICENSE
```

### File Responsibilities

| File | Purpose |
|---|---|
| app.py | Main application and RAG processing |
| requirements.txt | Python dependency management |
| Dockerfile | Container image configuration |
| docker-compose.yml | Container orchestration |
| run_app.sh | Local application startup |
| run_docker.sh | Container startup |
| setup.sh | Initial setup automation |
| setup_env.sh | Environment configuration |
| pdf_inputs/ | Sample PDF document directory |

---

## 6. Getting Started

### Prerequisites

- Python 3.8 or later
- Ollama
- Git
- Docker (optional)

### Step 1: Install Ollama

Download and install Ollama from:

https://ollama.com/download

### Step 2: Download the Language Model

```bash
ollama pull llama3.2:3b
```

### Step 3: Set Up the Python Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Start the Application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

---

## 7. Application Usage

1. Launch the application.
2. Upload PDF documents using the sidebar.
3. Select the document processing option.
4. Enter a question in the chat interface.
5. Review the generated response.
6. Expand the source section to inspect supporting passages.

Process the documents again whenever new files are added.

---

## 8. Docker Deployment

To run the application inside a Docker container:

```bash
docker-compose up --build
```

The application communicates with the Ollama service running
on the host machine.

Ensure Ollama is running and accessible from the container
before starting the application.

---

## 9. Model Configuration

The application supports alternative Ollama-compatible models.

Download the desired model:

```bash
ollama pull <model-name>
```

Update the model configuration in `app.py`:

```python
model = "llama3.2:3b"
```

Replace the model identifier with the downloaded model name.

---

## 10. Troubleshooting

| Issue | Suggested Solution |
|---|---|
| Model not found | Download the required model using Ollama |
| Response generation failed | Verify that the Ollama service is running |
| Missing Python packages | Reinstall dependencies from requirements.txt |
| Port 8501 unavailable | Stop the conflicting service or change the port |
| Slow document processing | Try smaller PDF files |

---

## 11. Future Development

- [ ] Persistent vector database integration
- [ ] Page-level source references
- [ ] Document and conversation history management
- [ ] Support for additional document formats
- [ ] REST API integration using FastAPI
- [ ] Configurable retrieval parameters
- [ ] Optional cloud-based LLM integration

---


