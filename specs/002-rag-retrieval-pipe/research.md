# Research & Decisions: RAG Chatbot: Retrieval Pipeline & Validation

**Branch**: `002-rag-retrieval-pipe` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document resolves the "NEEDS CLARIFICATION" items from the implementation plan and formalizes key decisions.

## 1. Logging Retrieval Relevance Score

- **Unknown**: What "relevance score" to log (from user step 7 in /sp.plan command)? Is it Qdrant's score, or a custom one?
- **Research**: Qdrant's search results inherently include a `score` field for each retrieved point, which represents the similarity score (e.g., cosine similarity) between the query vector and the point's vector. This score is a direct and quantifiable measure of relevance from the vector database's perspective.
- **Decision**: The `score` field returned directly by Qdrant's search API will be logged as the retrieval relevance score. This provides a consistent and objective measure of semantic similarity.

## 2. Ranking and Formatting Retrieved Results for Downstream Consumption

- **Unknown**: How to "rank and format results for downstream consumption" (user step 6 in /sp.plan command)? What is the expected format?
- **Research**: Downstream RAG systems (typically LLMs) expect context in a clear, digestible format. This usually involves presenting the `content` of the retrieved chunks along with source metadata (like `url`, `section`) to allow the LLM to attribute information and for the user to verify sources. Returning a structured format (e.g., list of dictionaries) is flexible for various consumers.
- **Decision**: The retrieval service will return a list of dictionaries. Each dictionary will represent a retrieved chunk and will contain:
    - `content`: The raw text of the chunk.
    - `url`: The source URL of the chunk.
    - `section`: The section identifier of the chunk.
    - `score`: The Qdrant relevance score.
    - `chunk_id`: The unique ID of the chunk in Qdrant.
    The list will be ordered by the `score` in descending order (highest relevance first).

## 3. Handling Scoped Retrieval (Chapter-specific/Cross-module)

- **Unknown**: How to handle "chapter-specific" or "cross-module" questions (user step 8 in /sp.plan command)? Does this imply adding filters to Qdrant queries based on URL patterns or metadata?
- **Research**: Qdrant's API supports rich filtering capabilities via its `filter` parameter in search queries. This allows specifying conditions on payload fields. Since Spec 1 stores `url` and `section` (as confirmed by user clarification) in the payload, these fields can be used to construct filters for scoped retrieval. For example, to retrieve from a specific chapter, a filter like `{"key": "url", "text_match": "docs/chapter-name"}` or `{"key": "section", "match": {"value": "Introduction"}}` could be used.
- **Decision**: The retrieval service will expose an optional `filters` parameter in its search function. This parameter will accept Qdrant-compatible filter conditions, enabling callers to specify scoped retrieval based on existing payload fields such as `url` and `section`. This approach provides flexibility without hardcoding specific chapter or module logic into the retrieval service itself.
