# Implementation Plan: RAG Chatbot: Agent & Backend API

**Branch**: `003-rag-agent-api` | **Date**: 2025-12-16 | **Spec**: [./spec.md](./spec.md)
**Input**: Feature specification from `specs/003-rag-agent-api/spec.md`

## Summary

This plan outlines the development of a FastAPI backend and an AI Agent using the OpenAI Agents SDK. The Agent will integrate with the Spec 2 retrieval pipeline to answer user questions about the book, ensuring responses are strictly grounded in retrieved content. It will support full-document and context-limited queries and expose API endpoints for frontend integration.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: `openai-agents`, `fastapi`, `uvicorn`, `pydantic`, `cohere` (for query embedding), `qdrant-client` (for retrieval service interaction), `python-dotenv`.
**Storage**: Interactions with Qdrant via Spec 2 retrieval service (no direct storage in this component).
**Testing**: `pytest`, `httpx` (for API testing).
**Target Platform**: FastAPI application (Python environment).
**Project Type**: Backend API service.
**Performance Goals**: API response latency < 2 seconds.
**Constraints**: Use OpenAI Agents SDK, FastAPI, Spec 2 retrieval pipeline without modification, no direct DB access, timeline: 3 days.
**Scale/Scope**: Handling user questions about the book content.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Academic Rigor**: Yes, the implementation will rely on official documentation for OpenAI Agents SDK, FastAPI, Cohere, and Qdrant.
- [x] **Hands-On Learning**: Yes, the output will be an executable FastAPI application with clear usage instructions.
- [x] **Accessibility & Clarity**: Yes, the code will be commented and follow clear Python idioms.
- [ ] **Verifiable Claims**: Not applicable for this software-only implementation.

## Project Structure

### Documentation (this feature)

```text
specs/003-rag-agent-api/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (API interface definitions)
└── tasks.md             # Phase 2 output (to be created by /sp.tasks)
```

### Source Code (repository root)

```text
chatbot_backend/
├── .env.example
├── main.py              # Existing (embedding generation)
├── retrieval_service.py # Existing (retrieval pipeline)
├── pyproject.toml
├── requirements.txt
├── agent_service.py     # NEW: OpenAI Agent logic and tools
└── api.py               # NEW: FastAPI application and endpoints
```

**Structure Decision**: The existing `chatbot_backend` directory will be extended with two new modules: `agent_service.py` to encapsulate the OpenAI Agent logic and tools, and `api.py` to define the FastAPI application and its endpoints. This modular approach separates concerns and allows for clear service boundaries.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| *None*    |            |                                     |