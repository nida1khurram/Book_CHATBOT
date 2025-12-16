# Tasks: RAG Chatbot: Agent & Backend API

**Input**: Design documents from `specs/003-rag-agent-api/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit test tasks are generated as TDD was not explicitly requested in the feature specification. However, independent testing for each User Story is defined below.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- All source code for this feature resides within the `chatbot_backend/` directory, extending existing modules or adding new ones.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic environment setup for FastAPI and the Agent.

- [x] T001 Verify `openai-agents`, `fastapi`, `uvicorn`, `pydantic` dependencies are installed and accessible: `chatbot_backend/pyproject.toml`, `chatbot_backend/requirements.txt`
- [x] T002 Configure `.env` for `OPENAI_API_KEY` and `OPENAI_MODEL_NAME`: `chatbot_backend/.env.example`
- [x] T003 [P] Implement base Pydantic models (`Source`, `AgentResponse`, `QueryRequest`, `SelectedTextQueryRequest`) from `data-model.md`: `chatbot_backend/models.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure setup for the FastAPI application and Agent.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create `api.py` with basic FastAPI application instance: `chatbot_backend/api.py`
- [x] T005 Create `agent_service.py` to house the OpenAI Agent logic: `chatbot_backend/agent_service.py`
- [x] T006 Initialize `RetrievalService` (from Spec 2) within `agent_service.py` to be used by the Agent: `chatbot_backend/agent_service.py`
- [x] T007 Initialize OpenAI Agents SDK client with configured LLM in `agent_service.py`: `chatbot_backend/agent_service.py`
- [x] T008 Define retrieval tool interface for the OpenAI Agent that calls Spec 2 pipeline: `chatbot_backend/agent_service.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Ask Conceptual Questions (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to ask general conceptual questions about the book via an API, and receive accurate answers strictly grounded in the book's content, along with source references.

**Independent Test**: Send a conceptual question via the API and verify that the response contains an accurate answer and correct source metadata, with no hallucinated content.

### Implementation for User Story 1

- [x] T009 [US1] Implement core `RAGAgent` class in `agent_service.py` to orchestrate retrieval and LLM interaction: `chatbot_backend/agent_service.py`
- [x] T010 [US1] Implement system prompt for the Agent emphasizing strict grounding in retrieved content: `chatbot_backend/agent_service.py`
- [x] T011 [US1] Create API endpoint `POST /chat/query` in `api.py` to receive `QueryRequest`: `chatbot_backend/api.py`
- [x] T012 [US1] Integrate `RAGAgent` with `POST /chat/query` endpoint to process general queries: `chatbot_backend/api.py`
- [x] T013 [US1] Structure API response to include `answer`, `sources`, and `retrieval_count`: `chatbot_backend/api.py`
- [x] T014 [US1] Implement graceful handling for invalid or empty retrieval results: `chatbot_backend/agent_service.py`, `chatbot_backend/api.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Ask Chapter-Specific Questions (Priority: P2)

**Goal**: As a user, I want to ask questions specific to a particular chapter or module of the book via an API, and receive accurate, grounded answers with source references.

**Independent Test**: Send a chapter-specific question via the API and verify that the response is accurate, grounded, and uses sources exclusively from the specified chapter.

### Implementation for User Story 2

- [x] T015 [US2] Modify `RAGAgent` to utilize `chapter_filter` and `section_filter` from `QueryRequest` in retrieval tool calls: `chatbot_backend/agent_service.py`
- [x] T016 [US2] Update `POST /chat/query` endpoint to pass `chapter_filter` and `section_filter` to the agent: `chatbot_backend/api.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Ask Questions Constrained to Selected Text (Priority: P2)

**Goal**: As a user, I want to ask questions about a specific piece of text I've selected, and receive an answer strictly within that provided context.

**Independent Test**: Send a question along with a block of text via the API and verify that the answer is derived solely from the provided text, with no external information or hallucinations.

### Implementation for User Story 3

- [x] T017 [US3] Create API endpoint `POST /chat/selected-text` in `api.py` to receive `SelectedTextQueryRequest`: `chatbot_backend/api.py`
- [x] T018 [US3] Implement logic in `RAGAgent` to handle `selected_text` as primary context for LLM, and use its source for retrieval filters: `chatbot_backend/agent_service.py`
- [x] T019 [US3] Integrate `RAGAgent` with `POST /chat/selected-text` endpoint: `chatbot_backend/api.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect overall API quality and documentation.

- [x] T020 Review and refine error handling and logging across `agent_service.py` and `api.py`: `chatbot_backend/agent_service.py`, `chatbot_backend/api.py`
- [x] T021 Run `quickstart.md` validation and update any necessary steps: `specs/003-rag-agent-api/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion
- **User Story 2 (Phase 4)**: Depends on User Story 1 completion
- **User Story 3 (Phase 5)**: Depends on User Story 1 completion (can be parallel with US2 if resource allows)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories.
- **User Story 2 (P2)**: Depends on User Story 1 for the base `/chat/query` endpoint and agent functionality.
- **User Story 3 (P2)**: Depends on User Story 1 for base agent functionality.

### Within Each User Story

- Pydantic models must be defined before API endpoints or agent usage.
- Retrieval Service must be initialized before agent uses it.
- Agent class structure before specific functionalities.
- API endpoints after agent functionalities they rely on.

### Parallel Opportunities

- T001, T002, T003 can be parallel within Phase 1.
- T004, T005, T006, T007, T008 can be parallel within Phase 2 if well-defined interfaces.
- User Story 2 and User Story 3 can be developed in parallel after User Story 1 is complete, if different teams/developers are working on them.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence