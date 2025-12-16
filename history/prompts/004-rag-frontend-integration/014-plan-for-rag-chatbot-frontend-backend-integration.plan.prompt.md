---
id: 014
title: Plan for RAG Chatbot Frontend & Backend Integration
stage: plan
date: 2025-12-16
surface: agent
model: gemini
feature: 004-rag-frontend-integration
branch: 004-rag-frontend-integration
user: 
command: /sp.plan RAG Chatbot Integration — Spec 4
labels: ["rag", "frontend", "backend", "integration", "plan"]
links:
  spec: ./specs/004-rag-frontend-integration/spec.md
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - specs/004-rag-frontend-integration/plan.md
  - specs/004-rag-frontend-integration/research.md
  - specs/004-rag-frontend-integration/data-model.md
  - specs/004-rag-frontend-integration/contracts/chatbot_api_client.ts
  - specs/004-rag-frontend-integration/quickstart.md
tests_yaml: |
  - null
prompt_text: |
  ---
  description: Execute the implementation planning workflow using the plan template to generate design artifacts.
  ---

  ## User Input

  ```text
  $ARGUMENTS
  ```

  You **MUST** consider the user input before proceeding (if not empty).

  ## Outline

  1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'm Groot' (or double-quote if possible: "I'm Groot").

  2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

  3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
     - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
     - Fill Constitution Check section from constitution
     - Evaluate gates (ERROR if violations unjustified)
     - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
     - Phase 1: Generate data-model.md, contracts/, quickstart.md
     - Phase 1: Update agent context by running the agent script
     - Re-evaluate Constitution Check post-design

  4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

  ## Phases

  ### Phase 0: Outline & Research

  1. **Extract unknowns from Technical Context** above:
     - For each NEEDS CLARIFICATION → research task
     - For each dependency → best practices task
     - For each integration → patterns task

  2. **Generate and dispatch research agents**:

     ```text
     For each unknown in Technical Context:
       Task: "Research {unknown} for {feature context}"
     For each technology choice:
       Task: "Find best practices for {tech} in {domain}"
     ```

  3. **Consolidate findings** in `research.md` using format:
     - Decision: [what was chosen]
     - Rationale: [why chosen]
     - Alternatives considered: [what else evaluated]

  **Output**: research.md with all NEEDS CLARIFICATION resolved

  ### Phase 1: Design & Contracts

  **Prerequisites:** `research.md` complete

  1. **Extract entities from feature spec** → `data-model.md`:
     - Entity name, fields, relationships
     - Validation rules from requirements
     - State transitions if applicable

  2. **Generate API contracts** from functional requirements:
     - For each user action → endpoint
     - Use standard REST/GraphQL patterns
     - Output OpenAPI/GraphQL schema to `/contracts/`

  3. **Agent context update**:
     - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType gemini`
     - These scripts detect which AI agent is in use
     - Update the appropriate agent-specific context file
     - Add only new technology from current plan
     - Preserve manual additions between markers

  **Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

  ## Key rules

  - Use absolute paths
  - ERROR on gate failures or unresolved clarifications

  ---

  As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

  1) Determine Stage
     - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

  2) Generate Title and Determine Routing:
     - Generate Title: 3–7 words (slug for filename)
     - Route is automatically determined by stage:
       - `constitution` → `history/prompts/constitution/`
       - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
       - `general` → `history/prompts/general/`

  3) Create and Fill PHR (Shell first; fallback agent‑native)
     - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
     - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
     - If the script fails:
       - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
       - Allocate an ID; compute the output path based on stage from step 2; write the file
       - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

  4) Validate + report
     - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
     - On failure: warn, don't block. Skip only for `/sp.phr`.


  /sp.plan RAG Chatbot Integration — Spec 4
  Steps:
  1. Create a reusable chatbot React component within Docusaurus.
  2. Add UI elements:
     - Chat input box
     - Send button
     - Response display area
     - Source reference display
  3. Implement text selection capture from the page content.
  4. Send user query + optional selected text to FastAPI endpoints.
  5. Handle backend responses and render answers in the UI.
  6. Add loading and error states.
  7. Configure environment variables for backend URL (local vs production).
  8. Test integration:
     - Local frontend + local backend
     - Deployed frontend + deployed backend
  9. Validate UX across multiple book pages.
response_text: |
  Completed the planning for "RAG Chatbot Integration — Spec 4: Frontend & Backend Integration". This included creating `plan.md`, `research.md`, `data-model.md`, `contracts/chatbot_api_client.ts`, and `quickstart.md`. The plan outlines the technical context, project structure, and detailed decisions for implementation. The agent context was updated to reflect the new technical stack.
outcome: completed
evaluation: All requested artifacts were created and the implementation plan was drafted based on the provided instructions.
---
