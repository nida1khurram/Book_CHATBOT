# Tasks: RAG Chatbot: Retrieval Pipeline & Validation

**Input**: Design documents from `specs/002-rag-retrieval-pipe/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit test tasks are generated as TDD was not explicitly requested in the feature specification. However, independent testing for User Story 1 is defined below.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- All source code for this feature resides within the `chatbot_backend/` directory, extending existing modules or adding new ones.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure the project environment is ready for retrieval pipeline development.

- [x] T001 Verify `qdrant-client` and `cohere` dependencies are installed and accessible: `chatbot_backend/pyproject.toml`, `chatbot_backend/requirements.txt`
- [x] T002 Configure `.env` for retrieval-specific environment variables if any (currently, existing are sufficient): `chatbot_backend/.env.example`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Ensure connection to Qdrant Cloud collection (`book_content`) created in Spec 1 is functional: `chatbot_backend/retrieval_service.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Retrieve Relevant Book Content (Priority: P1) 🎯 MVP

**Goal**: As a user of the RAG Chatbot, I want to retrieve the most relevant text chunks from the embedded book content based on my natural language query, so that the chatbot can provide accurate and contextually relevant answers.

**Independent Test**: The retrieval system can be tested by providing a natural language query and verifying that the returned top-k text chunks are semantically relevant to the query and include correct metadata.

### Implementation for User Story 1

- [x] T004 [US1] Create `retrieval_service.py` module and define `RetrievalService` class: `chatbot_backend/retrieval_service.py`
- [x] T005 [US1] Implement `__init__` method in `RetrievalService` to initialize Cohere and Qdrant clients: `chatbot_backend/retrieval_service.py`
- [x] T006 [US1] Implement a private method to generate query embeddings using Cohere API: `chatbot_backend/retrieval_service.py`
- [x] T007 [US1] Implement the `retrieve_chunks` method to perform Qdrant vector similarity search (top-k) and retrieve chunks: `chatbot_backend/retrieval_service.py`
- [x] T008 [US1] Extend `retrieve_chunks` to accept and apply Qdrant-compatible `filters` for scoped retrieval: `chatbot_backend/retrieval_service.py`
- [x] T009 [US1] Format retrieved Qdrant results into the defined output structure (`content`, `url`, `section`, `score`, `chunk_id`): `chatbot_backend/retrieval_service.py`
- [x] T010 [US1] Implement logging for retrieval metrics (latency, relevance score, source coverage): `chatbot_backend/retrieval_service.py`
- [x] T011 [US1] Create `test_retrieval.py` for manual testing and validation of `retrieve_chunks` functionality: `chatbot_backend/test_retrieval.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect overall script quality and documentation.

- [x] T012 Review and refine error handling and logging across `retrieval_service.py`: `chatbot_backend/retrieval_service.py`
- [x] T013 Run `quickstart.md` validation and update any necessary steps: `specs/002-rag-retrieval-pipe/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories.

### Within Each User Story

- Implementing the `RetrievalService` class and its initialization (`T004`, `T005`) should precede method implementations.
- Query embedding (`T006`) must be done before Qdrant search (`T007`).
- Result formatting (`T009`) should happen after Qdrant search.

### Parallel Opportunities

- Tasks within Phase 1 (T001, T002) can be seen as parallel if different files.
- T011 (Creating test script) can be done in parallel with other implementation tasks once the basic `RetrievalService` structure is in place.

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

---

## Notes

- [P] tasks = different files, no dependencies (for this feature, mainly applies to initial setup config tasks)
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
