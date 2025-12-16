# Data Model: RAG Chatbot: Retrieval Pipeline & Validation

**Branch**: `002-rag-retrieval-pipe` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document defines the data structures involved in the retrieval pipeline, focusing on inputs (query embeddings) and outputs (retrieved content).

## 1. Query Embedding

-   **Description**: A vector representation of the user's natural language query. This vector is used to perform similarity searches against the stored content embeddings in Qdrant.
-   **Type**: `float[]` (list of floating-point numbers).
-   **Dimension**: 1024 (matching the Cohere `embed-multilingual-v3.0` model used in Spec 1).

## 2. Retrieved Content (Output Format)

-   **Description**: Represents a single text chunk retrieved from Qdrant Cloud, along with its associated metadata and relevance score. This is the structured output of the retrieval service, designed for downstream RAG consumption.
-   **Structure**: A dictionary (or equivalent object) with the following fields:

| Field Name | Data Type | Description                                                    | Example                                                         |
|------------|-----------|----------------------------------------------------------------|-----------------------------------------------------------------|
| `content`    | `string`  | The raw text content of the retrieved chunk.                   | `"This section discusses advanced robotics principles."`        |
| `url`        | `string`  | The full URL of the source page from which the chunk was taken. | `"https://book-chatbot-sigma.vercel.app/docs/module1/chapter2"` |
| `section`    | `string`  | The section identifier within the source page.                 | `"Advanced Robotics"`                                           |
| `score`      | `float`   | The relevance score from Qdrant (e.g., cosine similarity).   | `0.857`                                                         |
| `chunk_id`   | `string`  | The unique ID of this specific chunk in the Qdrant collection. | `"a1b2c3d4-e5f6-7890-1234-567890abcdef"`                        |

## 3. Scoped Retrieval Filters (Input Parameter)

-   **Description**: Optional parameters used to narrow down the search space in Qdrant, allowing for retrieval from specific sections, chapters, or pages. These are passed as Qdrant-compatible filter conditions.
-   **Type**: `QdrantClient.models.Filter` object (or a dictionary that can be converted to one).
-   **Example**: `{"must": [{"key": "url", "match": {"text": "module1/chapter2"}}]}` (to filter by URL content).
