# Research & Decisions: RAG Embedding Generation

**Branch**: `1-rag-embedding-setup` | **Date**: 2025-12-16 | **Plan**: [./plan.md](./plan.md)

This document resolves the "NEEDS CLARIFICATION" items from the implementation plan.

## 1. Crawling Docusaurus URLs

- **Unknown**: How to efficiently get all content URLs from the Docusaurus site.
- **Research**: Docusaurus sites automatically generate a `sitemap.xml` file, which lists all available pages. This is the most efficient method for discovering all URLs without performing a recursive web crawl. The sitemap is typically located at the root of the site.
- **Decision**: The script will fetch and parse `https://book-chatbot-sigma.vercel.app/sitemap.xml` to gather the list of all page URLs. This avoids the complexity and overhead of a full crawl.

## 2. Managing API Keys and Secrets

- **Unknown**: How to securely manage API keys for Cohere and Qdrant Cloud.
- **Research**: The industry standard for managing secrets in local development and server environments is to use environment variables. A `.env` file is commonly used to store these variables locally, and a library like `python-dotenv` can load them into the environment.
- **Decision**: The script will use the `python-dotenv` library to load the `COHERE_API_KEY`, `QDRANT_URL`, and `QDRANT_API_KEY` from a `.env` file. A `.env.example` file will be provided to guide the user.

## 3. Extracting and Cleaning Text Content

- **Unknown**: How to best extract the main text content from each page, excluding navigation, footers, and code blocks.
- **Research**: The HTML structure of a Docusaurus page typically places the main content within a `<main>` HTML5 tag or a `div` with a specific, theme-related class. `BeautifulSoup` is the standard Python library for parsing HTML and extracting content from it. To remove unwanted elements, we can specifically target and exclude tags like `nav`, `footer`, and `code`.
- **Decision**: The script will use `BeautifulSoup` to parse the HTML of each fetched page. It will extract content primarily from the `<article>` tag, which is common in Docusaurus themes for the main document content. It will then find and remove all `<code>` blocks within that article to satisfy the requirement of not embedding code.

## 4. Text Chunking Strategy

- **Unknown**: How to handle text chunking with overlap.
- **Research**: Simple text splitting can break sentences and concepts. A better approach is to use a text splitter that is aware of sentence boundaries. The user specified chunks of ~800 tokens.
- **Decision**: We will implement a straightforward text chunking function. Given the 800-token target, a simple character-based split with overlap will be implemented initially (e.g., 4000 characters per chunk with 400 characters of overlap). This is a good starting point that can be refined with a more sophisticated token-aware library if needed.
