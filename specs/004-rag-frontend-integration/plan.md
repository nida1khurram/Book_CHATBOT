# Implementation Plan: RAG Chatbot: Frontend & Backend Integration

**Branch**: `004-rag-frontend-integration` | **Date**: 2025-12-16 | **Spec**: [./spec.md](./spec.md)
**Input**: Feature specification from `specs/004-rag-frontend-integration/spec.md`

## Summary

This plan outlines the integration of the RAG chatbot backend (FastAPI + OpenAI Agent from Spec 3) with the Docusaurus book frontend. A reusable, non-intrusive chatbot React component will be developed, enabling users to ask general questions or questions based on selected text. The frontend will communicate with the FastAPI backend, display answers in real-time with source references, and handle various UI states.

## Technical Context

**Language/Version**: TypeScript/JavaScript (React), Python 3.11 (FastAPI backend).
**Primary Dependencies**: Frontend: `@docusaurus/core`, `@docusaurus/preset-classic`, `react`, `axios` (for HTTP requests). Backend: FastAPI endpoints from Spec 3.
**Storage**: Frontend: Local state (React `useState`). Backend: Not applicable (interacts with FastAPI).
**Testing**: Frontend: `react-testing-library`, `jest`. Backend: (covered in Spec 3).
**Target Platform**: Docusaurus web application.
**Project Type**: Frontend integration with existing backend.
**Performance Goals**: UI updates within 3 seconds, responsive and non-intrusive.
**Constraints**: Docusaurus (React-based) frontend, FastAPI endpoints (Spec 3) backend, HTTP (JSON) communication, local/deployed environments, timeline: 2 days.
**Scale/Scope**: Chatbot accessible from all book pages.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Academic Rigor**: Yes, the implementation will rely on official documentation for Docusaurus, React, and FastAPI/OpenAPI.
- [x] **Hands-On Learning**: Yes, the output will be an interactive chatbot component with clear usage instructions.
- [x] **Accessibility & Clarity**: Yes, the UI will be designed to be non-intrusive and responsive, and code will follow clear idioms.
- [ ] **Verifiable Claims**: Not applicable for this software-only implementation.

## Project Structure

### Documentation (this feature)

```text
specs/004-rag-frontend-integration/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (API client definitions)
└── tasks.md             # Phase 2 output (to be created by /sp.tasks)
```

### Source Code (repository root)

```text
frontend/
├── src/
│   ├── components/
│   │   └── Chatbot/             # NEW: Directory for Chatbot component and sub-components
│   │       ├── Chatbot.tsx
│   │       ├── ChatInput.tsx
│   │       ├── ChatMessage.tsx
│   │       └── ChatToggle.tsx
│   ├── theme/                   # Potentially NEW: For Docusaurus swizzling if needed
│   │   └── Root.tsx             # NEW/MODIFIED: To embed Chatbot globally
│   └── api/                     # NEW: API client for backend
│       └── chatbotApiClient.ts
├── docusaurus.config.ts         # MODIFIED: To integrate chatbot
├── package.json                 # MODIFIED: Add axios dependency
├── package-lock.json            # MODIFIED
└── README.md                    # MODIFIED: Add instructions for chatbot
```

**Structure Decision**: A new `Chatbot` directory under `frontend/src/components` will house the main chatbot component and its sub-components. A dedicated `frontend/src/api/chatbotApiClient.ts` will manage communication with the FastAPI backend. Docusaurus configuration and potentially a `Root.tsx` file (via swizzling) will be modified to embed the chatbot globally.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| *None*    |            |                                     |