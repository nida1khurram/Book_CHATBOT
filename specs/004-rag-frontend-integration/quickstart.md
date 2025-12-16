# Quickstart: RAG Chatbot: Frontend & Backend Integration

**Branch**: `004-rag-frontend-integration` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This guide provides the steps to integrate the RAG Chatbot with the Docusaurus frontend and establish communication with the backend API. It assumes you have completed the setup for Spec 1, Spec 2, and Spec 3.

## 1. Prerequisites

-   Node.js (LTS version)
-   Docusaurus project (`frontend/` directory).
-   FastAPI backend (from Spec 3) running and accessible.

## 2. Setup

### a. Configure Backend API URL

The frontend needs to know where to send API requests. Configure this via a Docusaurus-specific environment variable.

1.  **For local development**: Create a `.env` file in the `frontend/` directory (if it doesn't exist) and add the backend URL:

    ```bash
    # frontend/.env
    DOCUSAURUS_CHATBOT_API_URL=http://localhost:8000
    ```

2.  **For deployed environments**: Set the `DOCUSAURUS_CHATBOT_API_URL` environment variable in your hosting platform (e.g., Netlify, Vercel, GitHub Pages) during the build process.

### b. Install Frontend Dependencies

Navigate to the `frontend/` directory and install `axios` for HTTP requests.

```bash
# cd frontend
npm install axios # or yarn add axios
```

### c. Integrate Chatbot Components

1.  **Create API Client**: Copy the contents of `specs/004-rag-frontend-integration/contracts/chatbot_api_client.ts` to `frontend/src/api/chatbotApiClient.ts`. This file will define the API interfaces and an `AxiosChatbotApiClient` implementation.

2.  **Create Chatbot React Components**:
    *   Create a directory `frontend/src/components/Chatbot/`.
    *   Implement `Chatbot.tsx`, `ChatInput.tsx`, `ChatMessage.tsx`, `ChatToggle.tsx` based on the design outlined in `plan.md`. These components will use React state for UI logic and `chatbotApiClient.ts` for backend communication.

3.  **Embed Chatbot Globally (Swizzling `Root` Component)**:
    *   Use Docusaurus "swizzling" to customize the `Root` component:
        ```bash
        cd frontend
        npm run swizzle @docusaurus/theme-classic Root -- --force # Use --force if it already exists
        ```
    *   Modify `frontend/src/theme/Root.tsx` to import and render your main `Chatbot.tsx` component. This will ensure the chatbot appears on all pages.

### d. Enable Text Selection Capture

Implement the global text selection capture logic (as decided in `research.md`) within the `Root.tsx` or `Chatbot.tsx` component. This involves attaching an event listener for `mouseup` and extracting selected text and its context.

## 3. Running the Docusaurus Frontend

Navigate to the `frontend/` directory and start the Docusaurus development server:

```bash
# cd frontend
npm start
```

The Docusaurus site will open in your browser (usually `http://localhost:3000`).

## 4. Testing and Validation

-   Open the Docusaurus site in your browser.
-   **Test SC-001**: Verify the chatbot toggle is visible and clickable on any page. Ensure it opens and closes the chatbot interface smoothly.
-   **Test SC-002 & SC-003**:
    -   Ask general questions and verify answers appear with sources.
    -   Select text on a page, then ask a question about it through the chatbot. Verify the answer is grounded in the selected text and its source is correctly displayed.
-   **Test SC-004**: Click on source links to ensure they navigate correctly.
-   **Test SC-005**: Observe the UI responsiveness and ensure the chatbot is non-intrusive.
-   **Test FR-008**: Test error handling by temporarily stopping the backend API and sending a query. Verify a user-friendly error message is displayed.

## 5. Deployment Considerations

-   Ensure `DOCUSAURUS_CHATBOT_API_URL` is configured correctly in your CI/CD pipeline or hosting provider's environment variables for production builds.
-   The FastAPI backend should be deployed and accessible from the frontend's deployed environment.
