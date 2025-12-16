# Research & Decisions: RAG Chatbot: Frontend & Backend Integration

**Branch**: `004-rag-frontend-integration` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document resolves the "NEEDS CLARIFICATION" items from the implementation plan and formalizes key decisions.

## 1. Chatbot UI Embedding Mechanism

-   **Unknown**: How will the chatbot UI be embedded (e.g., a floating component, a sidebar, a dedicated page)?
-   **Research**: Docusaurus is a React application, allowing standard React component integration. To have a component globally available across all pages, common approaches include:
    1.  **Swizzling**: Overriding an existing Docusaurus theme component (e.g., `Root` or `Layout`) to inject the chatbot. This is powerful but can be brittle with theme updates.
    2.  **Custom Plugin**: Creating a Docusaurus plugin to inject the component. More complex setup.
    3.  **Direct Import**: Importing and rendering the component within a common `_Layout` or `_Page` file if available and theme-agnostic.
    A floating, collapsible widget is user-friendly and non-intrusive.
-   **Decision**: The chatbot will be implemented as a floating, collapsible React component. To embed it globally, we will use Docusaurus's "swizzling" mechanism to inject the main chatbot component into the `Root` component (`frontend/src/theme/Root.tsx`). This ensures it appears on all book pages without modifying core Docusaurus files directly.

## 2. Text Selection Capture Mechanism

-   **Unknown**: What's the mechanism for "text selection capture" in Docusaurus (React context, global event listener, specific Docusaurus APIs)?
-   **Research**: Browsers provide `window.getSelection()` to retrieve the currently selected text. Attaching a global `mouseup` event listener to the `document` allows capturing this selection. To get the source URL, `window.location.href` is straightforward. Identifying the "section" requires DOM traversal: starting from the selected text's parent element and moving up until a suitable heading tag (`h1` through `h6`) or a Docusaurus-specific content block (`<article>`, `<div>` with `data-id` or class name) is found.
-   **Decision**:
    1.  An event listener will be attached to the `document` for the `mouseup` event.
    2.  When text is selected (`window.getSelection().toString()` is not empty), the selected text will be captured.
    3.  The source `url` will be `window.location.href`.
    4.  To determine the `section`, the DOM will be traversed upwards from the selected text's container. The `section` will be extracted from the nearest `h1-h6` tag's text content or a Docusaurus-specific element providing section information. If no specific section is found, a default (e.g., "Page Content") can be used.

## 3. React State Management Solution

-   **Unknown**: What specific React state management solution will be used (e.g., `useState`, `useReducer`, Redux, Zustand)?
-   **Research**: For a relatively isolated component like a chatbot that manages its own chat history, input, and UI states (open/closed, loading/error), React's built-in `useState` and `useReducer` hooks are generally sufficient. `Context API` can be used for sharing minor global states (e.g., chatbot visibility) without prop drilling, but for complex global state, dedicated libraries might be overkill.
-   **Decision**: React's `useState` hooks will be used for managing the local state of the chatbot component, including its visibility, input value, loading status, and conversation history. If any global state (e.g., a "chatbot is active" flag) is needed across the Docusaurus site, React's `Context API` will be considered for simple sharing.

## 4. Backend URL Management

-   **Unknown**: How will the backend URL be managed in deployed environments (e.g., Netlify/Vercel env vars, Docusaurus config)?
-   **Research**: Docusaurus, being a static site generator built on React/Webpack (or similar bundler), typically handles environment variables at build time. For local development, a `.env` file is common. For deployments, environment variables are set in the CI/CD pipeline or hosting platform (e.g., Netlify, Vercel). The variable needs to be prefixed correctly (e.g., `REACT_APP_` for Create React App, or `DOCUSAURUS_` for Docusaurus).
-   **Decision**: The backend API URL will be configured via a Docusaurus-specific environment variable, `process.env.DOCUSAURUS_CHATBOT_API_URL`. This variable will be accessed in the frontend code. For local development, it will be defined in a `.env` file in the `frontend` directory. For deployed environments, the hosting platform's environment variable management will be used to set `DOCUSAURUS_CHATBOT_API_URL` during the build process.

## 5. API Client Integration

-   **Research**: For making HTTP requests in React applications, `fetch` API is built-in and sufficient, but libraries like `axios` offer more features (interceptors, automatic JSON parsing, error handling). Given the JSON-based API, `axios` would simplify interactions.
-   **Decision**: Use `axios` for making HTTP requests to the FastAPI backend. A dedicated API client (`chatbotApiClient.ts`) will be created to encapsulate API calls, ensuring consistency and centralizing error handling.
