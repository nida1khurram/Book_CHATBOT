# Quickstart: RAG Chatbot: Retrieval Pipeline

**Branch**: `002-rag-retrieval-pipe` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This guide provides the steps to set up and interact with the RAG Chatbot Retrieval Pipeline. It assumes you have already completed the embedding generation from Spec 1.

## 1. Prerequisites

-   Python 3.10+
-   `uv` package manager (installed during Spec 1 setup).
-   `chatbot_backend` directory with `main.py`, `pyproject.toml`, `requirements.txt`, and a populated `.env` file from Spec 1.
-   Qdrant Cloud collection (`book_content`) populated with embeddings from Spec 1.

## 2. Setup

### a. Ensure Environment Variables Are Set

Make sure your `.env` file in the `chatbot_backend` directory contains the necessary API keys and URLs:

```bash
# .env
COHERE_API_KEY="your_cohere_api_key_here"
QDRANT_URL="your_qdrant_cloud_url_here"
QDRANT_API_KEY="your_qdrant_api_key_here"
QDRANT_COLLECTION_NAME="book_content"
```

### b. Install Dependencies (if not already done from Spec 1)

1.  Navigate into the `chatbot_backend` directory.
2.  Ensure your virtual environment is active and all dependencies are installed.

    ```bash
    # cd chatbot_backend
    uv venv # If not already created
    uv pip install -r requirements.txt
    ```

## 3. Interacting with the Retrieval Service

The core retrieval logic will be implemented in `chatbot_backend/retrieval_service.py`. You can interact with it by importing it into a script or a Python interpreter.

### Example Usage (in `chatbot_backend/test_retrieval.py` or a Python console)

```python
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
import cohere
from retrieval_service import RetrievalService # Assuming it's in the same directory

# Load environment variables
load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")

# Initialize clients
cohere_client = cohere.Client(COHERE_API_KEY)
qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# Initialize the RetrievalService
retrieval_service = RetrievalService(cohere_client, qdrant_client, QDRANT_COLLECTION_NAME)

# Example Query 1: Basic retrieval
query = "What is reinforcement learning?"
results = retrieval_service.retrieve_chunks(query, top_k=3)

print(f"--- Results for '{query}' ---")
for i, res in enumerate(results):
    print(f"Result {i+1} (Score: {res['score']:.4f}):")
    print(f"  URL: {res['url']}")
    print(f"  Section: {res['section']}")
    print(f"  Content: {res['content'][:200]}...") # Print first 200 chars
    print("-" * 20)

# Example Query 2: Scoped retrieval (e.g., within a specific module)
from qdrant_client.models import Filter, FieldCondition, MatchValue

scoped_filters = Filter(
    must=[
        FieldCondition(
            key="url",
            text=MatchValue(value="module1") # Assuming URLs contain 'module1' for this module
        )
    ]
)

query_scoped = "How do robots learn using sensors?"
results_scoped = retrieval_service.retrieve_chunks(query_scoped, top_k=2, filters=scoped_filters)

print(f"\n--- Scoped Results for '{query_scoped}' within 'module1' ---")
for i, res in enumerate(results_scoped):
    print(f"Result {i+1} (Score: {res['score']:.4f}):")
    print(f"  URL: {res['url']}")
    print(f"  Section: {res['section']}")
    print(f"  Content: {res['content'][:200]}...")
    print("-" * 20)

# Further validation can be done by examining the contents of 'results'
# to check semantic relevance, metadata integrity, and response consistency.
```

## 4. Evaluation and Validation

-   Run the example queries and inspect the output.
-   Verify that the retrieved chunks are semantically relevant to the query.
-   Confirm that `url`, `section`, `chunk_id`, `content`, and `score` are present and correct in the metadata.
-   Measure the latency for typical queries to ensure it meets the `< 500ms` goal for real-time usage.
-   Add more diverse queries covering different chapters and modules for comprehensive testing.
