# Research & Decisions: RAG Chatbot: Agent & Backend API

**Branch**: `003-rag-agent-api` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document resolves the "NEEDS CLARIFICATION" items from the implementation plan and formalizes key decisions.

## 1. LLM Selection for OpenAI Agents SDK

-   **Unknown**: What specific LLM will be used with OpenAI Agents SDK (e.g., GPT-4, GPT-3.5)?
-   **Research**: The OpenAI Agents SDK is compatible with various OpenAI models. `gpt-4` offers superior reasoning and contextual understanding, making it ideal for grounded RAG, but typically at a higher cost and potentially slower response time. `gpt-3.5-turbo` provides a good balance of performance and cost-effectiveness for many RAG applications. Both can be configured through the SDK.
-   **Decision**: For initial development and testing, `gpt-3.5-turbo` will be used as the default LLM within the OpenAI Agents SDK for cost-efficiency and speed. The model name will be configurable via an environment variable (`OPENAI_MODEL_NAME`) to allow easy switching to `gpt-4` or other compatible models for production or higher quality requirements.

## 2. Confidence / Retrieval Count in API Response

-   **Unknown**: How will "confidence / retrieval count" be determined/calculated (user step 6 in /sp.plan command)?
-   **Research**: "Retrieval count" is a straightforward metric, simply being the number of text chunks retrieved by the Spec 2 pipeline. "Confidence" in LLM-generated answers is complex and often subjective. While some LLMs might offer token-level probabilities, translating this to a reliable overall answer confidence score for RAG is an active research area and beyond the scope of a foundational implementation.
-   **Decision**: The API response will include the `retrieval_count` (the number of relevant chunks retrieved by the Spec 2 pipeline). An explicit "confidence" score will *not* be calculated or returned initially, as it lacks a clear, robust definition for this implementation phase. Future enhancements could explore LLM-generated confidence or user-feedback-based metrics.

## 3. Passing and Utilizing User-Selected Text for Constrained Queries

-   **Unknown**: How will the "selected text" be passed to the agent and then used for constrained queries to the retrieval tool?
-   **Research**: The FastAPI endpoint will receive the `selected_text` directly. This text, along with its source `url` and `section` (if available), provides a strong constraint for the Agent. The Agent needs to be instructed to prioritize this context. The retrieval tool can also use filters based on the source of the selected text to ensure only relevant chunks are considered, making the search more precise.
-   **Decision**:
    1.  The FastAPI endpoint for `POST /chat/selected-text` will accept `query`, `selected_text`, and optional `selected_text_source_url` and `selected_text_source_section`.
    2.  Within the Agent, if `selected_text` is provided, this text will be primarily used as context for the LLM. The Agent's prompt will explicitly instruct the LLM to answer *only* from this provided `selected_text` and any additional chunks retrieved.
    3.  The retrieval tool (Spec 2 pipeline) will be invoked with `filters` based on `selected_text_source_url` and `selected_text_source_section` (if provided) to narrow down the Qdrant search to the specific context from which the text was selected. This ensures the retrieved chunks are highly relevant to the provided selected text's origin.

## 4. FastAPI Endpoint Request and Response Models

-   **Unknown**: What are the exact API request/response models for the FastAPI endpoints?
-   **Research**: FastAPI leverages Pydantic for data validation, serialization, and automatic OpenAPI schema generation. Clear and robust Pydantic models ensure data integrity and good API documentation.
-   **Decision**:
    -   **`POST /chat/query` Endpoint**:
        -   **Request Model (`QueryRequest`)**:
            -   `query`: `str` (user's question)
            -   `chapter_filter`: `Optional[str]` (e.g., "module1_chapter1")
            -   `section_filter`: `Optional[str]` (e.g., "Introduction to RL")
        -   **Response Model (`AgentResponse`)**:
            -   `answer`: `str` (LLM-generated grounded answer)
            -   `sources`: `List[Source]` (list of source objects)
            -   `retrieval_count`: `int` (number of chunks retrieved)
    -   **`POST /chat/selected-text` Endpoint**:
        -   **Request Model (`SelectedTextQueryRequest`)**:
            -   `query`: `str` (user's question about selected text)
            -   `selected_text`: `str` (the text selected by the user)
            -   `selected_text_source_url`: `Optional[str]` (URL of the page where text was selected)
            -   `selected_text_source_section`: `Optional[str]` (section from where text was selected)
        -   **Response Model (`AgentResponse`)**:
            -   `answer`: `str`
            -   `sources`: `List[Source]`
            -   `retrieval_count`: `int`
    -   **Common Sub-Model (`Source`)**:
        -   `url`: `str`
        -   `section`: `str`
        -   `content_snippet`: `str` (short snippet from the retrieved chunk for context)
        -   `chunk_id`: `str` (Qdrant chunk ID)
    -   All models will be defined in `contracts/main_api.py`.
