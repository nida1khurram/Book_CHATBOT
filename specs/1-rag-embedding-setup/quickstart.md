# Quickstart: Embedding Generation Script

**Branch**: `1-rag-embedding-setup` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This guide provides the steps to set up and run the embedding generation script.

## 1. Prerequisites

-   Python 3.10+
-   `uv` package manager. If you don't have it, install it: `pip install uv`

## 2. Setup

### a. Create the Project Directory

A new directory, `chatbot_backend`, will be created to house the script.

### b. Set Up Environment Variables

1.  Create a file named `.env` inside the `chatbot_backend` directory.
2.  Copy the contents of `.env.example` into it and fill in the values.

    ```bash
    # .env
    COHERE_API_KEY="your_cohere_api_key"
    QDRANT_URL="your_qdrant_cloud_url"
    QDRANT_API_KEY="your_qdrant_api_key"
    QDRANT_COLLECTION_NAME="book_content"
    ```

### c. Install Dependencies

1.  Navigate into the `chatbot_backend` directory.
2.  Create a virtual environment and install the required packages using `uv`.

    ```bash
    # cd chatbot_backend
    uv venv
    uv pip install -r requirements.txt
    ```

## 3. Running the Script

Once the setup is complete, you can run the embedding generation process from within the `chatbot_backend` directory:

```bash
# Make sure your virtual environment is activated
# On Windows (PowerShell): .\.venv\Scripts\Activate.ps1
# On macOS/Linux: source .venv/bin/activate

python main.py
```

The script will perform the following actions:
1.  Fetch all URLs from the book's sitemap.
2.  Extract and clean text from each URL.
3.  Chunk the text into smaller segments.
4.  Generate embeddings for each chunk using Cohere.
5.  Upsert the embeddings and metadata to your Qdrant Cloud collection.
6.  Generate a `embedding_report.json` file with statistics about the process.
