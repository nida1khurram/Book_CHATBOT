# Data Model: RAG Chatbot: Agent & Backend API

**Branch**: `003-rag-agent-api` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document defines the Pydantic models for the FastAPI request and response payloads, ensuring clear API contracts and data validation.

## 1. Request Models

### 1.1 `QueryRequest`

-   **Description**: Represents a request for a general or filtered question to the RAG Agent.
-   **Fields**:

| Field Name     | Data Type          | Optional | Description                                                              |
|----------------|--------------------|----------|--------------------------------------------------------------------------|
| `query`        | `str`              | No       | The user's natural language question.                                    |
| `chapter_filter` | `Optional[str]`    | Yes      | An optional filter to constrain retrieval to a specific chapter (e.g., "module1_chapter1"). |
| `section_filter` | `Optional[str]`    | Yes      | An optional filter to constrain retrieval to a specific section (e.g., "Introduction to RL"). |

### 1.2 `SelectedTextQueryRequest`

-   **Description**: Represents a request for a question constrained by a user-selected text snippet.
-   **Fields**:

| Field Name               | Data Type          | Optional | Description                                                              |
|--------------------------|--------------------|----------|--------------------------------------------------------------------------|
| `query`                  | `str`              | No       | The user's natural language question about the selected text.            |
| `selected_text`          | `str`              | No       | The text snippet selected by the user.                                   |
| `selected_text_source_url` | `Optional[str]`    | Yes      | The URL of the page where the text was selected, for context filtering.  |
| `selected_text_source_section` | `Optional[str]`    | Yes      | The section within the page where the text was selected, for context filtering. |

## 2. Response Models

### 2.1 `Source`

-   **Description**: Represents a single source document (retrieved chunk) that contributed to the agent's answer.
-   **Fields**:

| Field Name       | Data Type | Description                                                    |
|------------------|-----------|----------------------------------------------------------------|
| `url`            | `str`     | The URL of the source page.                                    |
| `section`        | `str`     | The section identifier within the source page.                 |
| `content_snippet` | `str`     | A short snippet from the retrieved chunk for context.          |
| `chunk_id`       | `str`     | The unique ID of this specific chunk in the Qdrant collection. |

### 2.2 `AgentResponse`

-   **Description**: The standard response format from the RAG Agent API.
-   **Fields**:

| Field Name        | Data Type          | Description                                                    |
|-------------------|--------------------|----------------------------------------------------------------|
| `answer`          | `str`              | The LLM-generated grounded answer to the user's query.         |
| `sources`         | `List[Source]`     | A list of source documents used to generate the answer.        |
| `retrieval_count` | `int`              | The number of text chunks retrieved by the Spec 2 pipeline.    |
