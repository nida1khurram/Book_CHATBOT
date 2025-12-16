# Tasks: RAG Chatbot: Frontend & Backend Integration

**Input**: Design documents from `specs/004-rag-frontend-integration/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit test tasks are generated as TDD was not explicitly requested in the feature specification. However, independent testing for each User Story is defined below.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- All frontend source code for this feature resides within the `frontend/` directory, extending existing modules or adding new ones.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic environment setup for the Docusaurus frontend.

- [x] T001 Install `axios` dependency: `frontend/package.json`
- [x] T002 Configure `DOCUSAURUS_CHATBOT_API_URL` environment variable for local development: `frontend/.env` (example)
- [x] T003 Implement `chatbotApiClient.ts` with TypeScript types and Axios-based API client methods: `frontend/src/api/chatbotApiClient.ts`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core UI component structure and global integration for the chatbot.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create `Chatbot/` directory and basic `Chatbot.tsx` component: `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T005 [P] Create `ChatInput.tsx` component within `Chatbot/`: `frontend/src/components/Chatbot/ChatInput.tsx`
- [x] T006 [P] Create `ChatMessage.tsx` component within `Chatbot/`: `frontend/src/components/Chatbot/ChatMessage.tsx`
- [x] T007 [P] Create `ChatToggle.tsx` component within `Chatbot/`: `frontend/src/components/Chatbot/ChatToggle.tsx`
- [x] T008 Implement Docusaurus swizzling for `Root.tsx` and inject main `Chatbot.tsx` component globally: `frontend/src/theme/Root.tsx`
- [x] T009 Implement text selection capture mechanism and store in `Chatbot` component state: `frontend/src/theme/Root.tsx`, `frontend/src/components/Chatbot/Chatbot.tsx`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Ask General Book Questions (Priority: P1) 🎯 MVP

**Goal**: As a user of the Docusaurus book, I want to open a chatbot interface from any page, ask a general question about the book, and receive a grounded answer with source references.

**Independent Test**: Open the chatbot on any book page, input a general question, and verify the UI displays an accurate, grounded answer with clickable source references.

### Implementation for User Story 1

- [x] T010 [US1] Implement chat input and send functionality in `ChatInput.tsx`: `frontend/src/components/Chatbot/ChatInput.tsx`
- [x] T011 [US1] Integrate `chatbotApiClient.ts` to send general queries (`POST /chat/query`) from `Chatbot.tsx`: `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T012 [US1] Handle backend responses and display agent's answer and sources in `ChatMessage.tsx` within `Chatbot.tsx`: `frontend/src/components/Chatbot/ChatMessage.tsx`, `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T013 [US1] Implement basic UI state management (`useState`) for `isLoading`, `error`, `messages` in `Chatbot.tsx`: `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T014 [US1] Implement clickable source references (URLs) in `ChatMessage.tsx`: `frontend/src/components/Chatbot/ChatMessage.tsx`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Ask Questions on Selected Text (Priority: P1)

**Goal**: As a user, I want to select a piece of text on a book page, open the chatbot, and ask a question specifically about the selected text, receiving an answer strictly limited to that context with source references.

**Independent Test**: Select a paragraph on a book page, open the chatbot, ask a question about the selected text, and verify the answer is accurate, grounded in the selected text, and includes relevant source references (pointing to the selected text's origin).

### Implementation for User Story 2

- [x] T015 [US2] Modify `ChatInput.tsx` to include an option to use selected text with the query: `frontend/src/components/Chatbot/ChatInput.tsx`
- [x] T016 [US2] Extend `chatbotApiClient.ts` integration to send selected text queries (`POST /chat/selected-text`) from `Chatbot.tsx`: `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T017 [US2] Ensure selected text and its source context (URL, section) are correctly passed to the backend API via the client: `frontend/src/components/Chatbot/Chatbot.tsx`

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect overall UI quality and documentation.

- [x] T018 Review and refine error handling and loading states in `Chatbot.tsx`: `frontend/src/components/Chatbot/Chatbot.tsx`
- [x] T019 Ensure UI remains responsive and non-intrusive across different screen sizes: `frontend/src/components/Chatbot/`, `frontend/src/theme/Root.tsx`
- [x] T020 Run `quickstart.md` validation and update any necessary steps: `specs/004-rag-frontend-integration/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion
- **User Story 2 (Phase 4)**: Depends on Foundational phase completion and User Story 1 (for base chatbot functionality)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories.
- **User Story 2 (P1)**: Depends on User Story 1 for the base chatbot UI and API communication logic.

### Within Each User Story

- API client (`T003`) must be implemented before API calls in `Chatbot.tsx`.
- Base components (`T004`-`T007`) before integration (`T008`).
- Text selection capture (`T009`) before using selected text in queries (`T015`).

### Parallel Opportunities

- T005, T006, T007 (individual UI components) can be developed in parallel.
- Once Foundational (Phase 2) is done, aspects of User Story 1 and User Story 2 implementation can be parallelized, especially UI parts, if API endpoints are stable.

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

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
