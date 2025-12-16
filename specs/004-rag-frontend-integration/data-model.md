# Data Model: RAG Chatbot: Frontend & Backend Integration

**Branch**: `004-rag-frontend-integration` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document defines the data structures for the frontend state of the chatbot and the data exchange format with the backend API.

## 1. Frontend Chatbot State (`ChatbotState`)

-   **Description**: Represents the internal state of the chatbot component in the Docusaurus frontend.
-   **Structure**:

| Field Name     | Data Type               | Description                                                        |
|----------------|-------------------------|--------------------------------------------------------------------|
| `isOpen`       | `boolean`               | Indicates if the chatbot interface is currently open or collapsed. |
| `isLoading`    | `boolean`               | Indicates if an API call is in progress.                           |
| `error`        | `string`                | Stores an error message if an API call fails.                      |
| `messages`     | `List<ChatMessage>`     | The history of messages displayed in the chat interface.           |
| `currentInput` | `string`                | The current text entered by the user in the input box.             |
| `selectedText` | `Optional<SelectedTextContext>` | Stores the currently selected text from the page, if any.        |

## 2. Chat Message (`ChatMessage`)

-   **Description**: Represents a single message (user query or agent response) in the chatbot's conversation history.
-   **Structure**:

| Field Name  | Data Type          | Description                                                    |
|-------------|--------------------|----------------------------------------------------------------|
| `id`        | `string`           | A unique identifier for the message (e.g., UUID).              |
| `type`      | `"user" \| "agent"` | The sender of the message.                                     |
| `text`      | `string`           | The content of the message.                                    |
| `sources`   | `Optional<List<Source>>` | A list of source documents for agent responses, if available. |

## 3. Selected Text Context (`SelectedTextContext`)

-   **Description**: Holds information about the text currently selected by the user on the Docusaurus page.
-   **Structure**:

| Field Name  | Data Type | Description                                                        |
|-------------|-----------|--------------------------------------------------------------------|
| `text`      | `string`  | The actual text snippet selected by the user.                      |
| `url`       | `string`  | The URL of the page where the text was selected.                   |
| `section`   | `string`  | The section within the page where the text was selected.           |

## 4. Backend API Data Structures (Mirroring Spec 3 Contracts)

The frontend will send and receive data structures that mirror the backend API contracts defined in `specs/003-rag-agent-api/contracts/main_api.py`.

### 4.1 Request Models

-   **`QueryRequest`**: (Corresponds to `QueryRequest` in backend contract)
    -   `query`: `string`
    -   `chapter_filter`: `Optional<string>`
    -   `section_filter`: `Optional<string>`
-   **`SelectedTextQueryRequest`**: (Corresponds to `SelectedTextQueryRequest` in backend contract)
    -   `query`: `string`
    -   `selected_text`: `string`
    -   `selected_text_source_url`: `Optional<string>`
    -   `selected_text_source_section`: `Optional<string>`

### 4.2 Response Models

-   **`Source`**: (Corresponds to `Source` in backend contract)
    -   `url`: `string`
    -   `section`: `string`
    -   `content_snippet`: `string`
    -   `chunk_id`: `string`
-   **`AgentResponse`**: (Corresponds to `AgentResponse` in backend contract)
    -   `answer`: `string`
    -   `sources`: `List<Source>`
    -   `retrieval_count`: `number`
