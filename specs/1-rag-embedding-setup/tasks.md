# Tasks: RAG Chatbot Integration — Spec 1: Embedding Generation

**Input**: Design documents from `specs/1-rag-embedding-setup/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit test tasks are generated as TDD was not explicitly requested in the feature specification. However, independent testing for User Story 1 is defined below.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- All source code for this feature resides within the `chatbot_backend/` directory.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create `chatbot_backend` directory and initial project files (`pyproject.toml`, `requirements.txt`, `.env.example`, `main.py`): `chatbot_backend/`
- [x] T002 Configure `uv` project with dependencies: `chatbot_backend/pyproject.toml`, `chatbot_backend/requirements.txt`
- [x] T003 [P] Configure environment variable loading: `chatbot_backend/main.py`, `chatbot_backend/.env.example`
- [x] T004 [P] Implement basic logging setup: `chatbot_backend/main.py`
- [x] T005 [P] Initialize Cohere and Qdrant clients within `main`: `chatbot_backend/main.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Qdrant collection (`book_content`) with specified vector parameters (`1024` dimensions, `COSINE` distance) if it doesn't exist: `chatbot_backend/main.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Developer Generates Embeddings for the Book (Priority: P1) 🎯 MVP

**Goal**: As a developer, I want to run a single process that takes all the published book content, generates embeddings for it, and stores them in a vector database, so that the content is ready for a retrieval-augmented generation (RAG) system.

**Independent Test**: The process can be tested by running it and then querying the Qdrant Cloud database to verify that the expected number of vectors and their associated metadata have been created and stored correctly.

### Implementation for User Story 1

- [x] T007 [US1] Implement `get_all_urls` function to fetch URLs from `sitemap.xml`: `chatbot_backend/main.py`
- [x] T008 [US1] Implement `extract_text_from_url` function to download HTML, parse it, and extract clean content from `<article>` tags, removing `code` blocks: `chatbot_backend/main.py`
- [x] T009 [US1] Implement `chunk_text` function for character-based text chunking (~4000 chars with ~400 overlap): `chatbot_backend/main.py`
- [x] T010 [US1] Implement `embed_chunks` function using Cohere API (`embed-multilingual-v3.0` model): `chatbot_backend/main.py`
- [x] T011 [US1] Implement `save_chunk_to_qdrant` function to upsert embeddings and metadata (id, url, content, chunk_index): `chatbot_backend/main.py`
- [x] T012 [US1] Implement `main` orchestration logic to call all functions sequentially and handle overall flow: `chatbot_backend/main.py`
- [x] T013 [US1] Implement JSON report generation summarizing the embedding process: `chatbot_backend/main.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories or overall script quality

- [x] T014 Review and refine error handling and logging across all functions in `main.py`: `chatbot_backend/main.py`
- [x] T015 Run `quickstart.md` validation and update any necessary steps: `specs/1-rag-embedding-setup/quickstart.md`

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

- Core implementation functions (`get_all_urls`, `extract_text_from_url`, `chunk_text`, `embed_chunks`, `save_chunk_to_qdrant`) should be implemented before the main orchestration logic.

### Parallel Opportunities

- Tasks T003, T004, T005 can run in parallel within Phase 1.
- Within User Story 1, tasks T007-T011 (individual function implementations) can be considered highly parallelizable if separate team members were assigned specific functions to implement, assuming clear interface contracts. However, for a single agent, they will be sequential.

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
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
