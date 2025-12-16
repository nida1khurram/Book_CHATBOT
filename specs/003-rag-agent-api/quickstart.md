# Quickstart: RAG Chatbot: Agent & Backend API

**Branch**: `003-rag-agent-api` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This guide provides the steps to set up and interact with the RAG Chatbot Backend API. It assumes you have already completed the embedding generation (Spec 1) and retrieval pipeline (Spec 2) setup.

## 1. Prerequisites

-   Python 3.10+
-   `uv` package manager (installed during Spec 1 setup).
-   `chatbot_backend` directory with `main.py`, `retrieval_service.py`, `pyproject.toml`, `requirements.txt`, and a populated `.env` file.
-   Qdrant Cloud collection (`book_content`) populated with embeddings from Spec 1.
-   An OpenAI API Key for the LLM used by the OpenAI Agents SDK.

## 2. Setup

### a. Ensure Environment Variables Are Set

Make sure your `.env` file in the `chatbot_backend` directory contains the necessary API keys and URLs. Add your OpenAI API key and specify the LLM model name.

```bash
# .env
COHERE_API_KEY="your_cohere_api_key_here"
QDRANT_URL="your_qdrant_cloud_url_here"
QDRANT_API_KEY="your_qdrant_api_key_here"
QDRANT_COLLECTION_NAME="book_content"

OPENAI_API_KEY="your_openai_api_key_here"
OPENAI_MODEL_NAME="gpt-3.5-turbo" # or gpt-4
```

### b. Install Dependencies (if not already done from Spec 1/2)

1.  Navigate into the `chatbot_backend` directory.
2.  Ensure your virtual environment is active and all dependencies are installed. Update `pyproject.toml` and `requirements.txt` with new dependencies (`openai-agents`, `fastapi`, `uvicorn`, `pydantic`).

    ```bash
    # cd chatbot_backend
    uv venv # If not already created
    uv pip install -r requirements.txt # Make sure this includes new dependencies
    ```

## 3. Running the FastAPI Application

The API will be implemented in `chatbot_backend/api.py`. To run the application, navigate to the `chatbot_backend` directory, activate your virtual environment, and use `uvicorn`.

```bash
# cd chatbot_backend
# Activate your virtual environment (e.g., source .venv/bin/activate on Linux/macOS or .\.venv\Scripts\Activate.ps1 on Windows)

uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

The API will be accessible at `http://localhost:8000`. You can view the OpenAPI documentation at `http://localhost:8000/docs`.

## 4. Interacting with the API Endpoints

You can interact with the API using `curl`, `httpx` (in Python), or directly through the Swagger UI at `http://localhost:8000/docs`.

### Example Query 1: Ask a general question (`POST /chat/query`)

```bash
curl -X POST "http://localhost:8000/chat/query" \
-H "Content-Type: application/json" \
-d 
'{ 
  "query": "What are the main components of a robotic arm?",
  "chapter_filter": null,
  "section_filter": null
}'
```

### Example Query 2: Ask a chapter-specific question (`POST /chat/query`)

```bash
curl -X POST "http://localhost:8000/chat/query" \
-H "Content-Type: application/json" \
-d 
'{ 
  "query": "Describe the kinematics of robotic manipulators.",
  "chapter_filter": "module1_chapter3",
  "section_filter": null
}'
```

### Example Query 3: Ask a question constrained by selected text (`POST /chat/selected-text`)

Assume `selected_text` is a block of text you copied from a specific URL and section of the book.

```bash
curl -X POST "http://localhost:8000/chat/selected-text" \
-H "Content-Type: application/json" \
-d 
'{ 
  "query": "What is meant by 'forward kinematics' in this context?",
  "selected_text": "Forward kinematics is the process of calculating the position and orientation of the end-effector given the joint angles of a robotic arm.",
  "selected_text_source_url": "https://book-chatbot-sigma.vercel.app/docs/module1_chapter3",
  "selected_text_source_section": "Forward Kinematics"
}'
```

## 5. Evaluation and Validation

-   Send various queries and observe the API responses.
-   Verify that the agent's answer is accurate and strictly grounded in the book content.
-   Check that no hallucinated content is present.
-   Confirm that the API response includes the `answer`, `sources` (with `url`, `section`, `content_snippet`, `chunk_id`), and `retrieval_count`.
-   Test different query types: conceptual, chapter-specific, and selected-text constrained.
-   Measure response latency to ensure it meets the `< 2 seconds` goal.
-   Test edge cases, such as queries for which no relevant content is retrieved.
