import os
import uuid
import requests
from bs4 import BeautifulSoup
from qdrant_client import QdrantClient, models
import cohere
from dotenv import load_dotenv
import logging
import json
import time

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load environment variables
load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")
DOCUSAURUS_BASE_URL = os.getenv("DOCUSAURUS_BASE_URL")
SITEMAP_PATH = os.getenv("SITEMAP_PATH")

# Initialize clients (will be initialized in main to handle potential None values)
co = None
qdrant_client = None

def get_all_urls(base_url: str, sitemap_path: str) -> list[str]:
    """
    Fetches and parses the sitemap to extract all URLs.
    """
    sitemap_url = f"{base_url}{sitemap_path}"
    logging.info(f"Fetching sitemap from: {sitemap_url}")
    try:
        response = requests.get(sitemap_url)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        soup = BeautifulSoup(response.content, 'xml')
        urls = [loc.text for loc in soup.find_all('loc')]
        logging.info(f"Found {len(urls)} URLs in the sitemap.")
        return urls
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching sitemap from {sitemap_url}: {e}")
        return []
    except Exception as e:
        logging.error(f"Error parsing sitemap: {e}")
        return []

def extract_text_from_url(url: str) -> str:
    """
    Downloads HTML from a URL, parses it, and extracts clean text from the main content area,
    excluding navigation, footers, and code blocks.
    """
    logging.info(f"Extracting text from: {url}")
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        # Try to find the main content div based on Docusaurus structure
        # Common Docusaurus content classes: 'main-wrapper', 'docs-wrapper', 'markdown'
        # Or look for <article> tag which often contains the main content
        main_content = soup.find('article')
        if not main_content:
            # Fallback to a more general content area or the body if article is not found
            main_content = soup.find(class_='main-wrapper') or soup.find(class_='docItemContainer_node_modules-@docusaurus-theme-classic-lib-theme-DocItem-styles-module') or soup.body

        if not main_content:
            logging.warning(f"Could not find main content for {url}. Returning full body text.")
            main_content = soup.body
            if not main_content:
                return ""

        # Remove unwanted elements (e.g., nav, footer, code, headers that might not be part of core text)
        for selector in ['nav', 'footer', 'header', '.navbar', '.doc-navigation', 'aside', 'script', 'style', 'code']:
            for item in main_content.find_all(selector):
                item.decompose()

        # Get text and clean up whitespace
        text = main_content.get_text(separator=' ', strip=True)
        return text
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching content from {url}: {e}")
        return ""
    except Exception as e:
        logging.error(f"Error parsing content from {url}: {e}")
        return ""

def chunk_text(text: str, chunk_size: int = 800, overlap_size: int = 50) -> list[str]:
    """
    Splits text into approximately chunk_size token segments with overlap.
    A simple character-based chunking is used for now.
    """
    if not text:
        return []

    # Estimate character count for ~800 tokens, assuming 1 token ~ 4 characters
    char_chunk_size = chunk_size * 4
    char_overlap_size = overlap_size * 4

    chunks = []
    start_idx = 0
    while start_idx < len(text):
        end_idx = min(start_idx + char_chunk_size, len(text))
        chunk = text[start_idx:end_idx]
        chunks.append(chunk)

        if end_idx == len(text):
            break

        start_idx += (char_chunk_size - char_overlap_size)
        # Ensure we don't go backwards or get stuck
        if char_chunk_size - char_overlap_size <= 0:
            logging.warning("Chunk size is less than or equal to overlap size, skipping overlap.")
            start_idx = end_idx # Move to the end of the current chunk

    logging.info(f"Original text length: {len(text)} characters, split into {len(chunks)} chunks.")
    return chunks

def embed_chunks(chunks: list[str]) -> list[list[float]]:
    """
    Generates embeddings for a list of text chunks using Cohere API.
    """
    if not chunks:
        return []
    if co is None:
        logging.error("Cohere client not initialized.")
        return []

    logging.info(f"Generating embeddings for {len(chunks)} chunks...")
    try:
        # Cohere's embed-multilingual-v3.0 is mentioned in the spec
        response = co.embed(
            texts=chunks,
            model="embed-multilingual-v3.0",
            input_type="search_document"
        )
        embeddings = response.embeddings
        logging.info(f"Generated {len(embeddings)} embeddings.")
        return embeddings
    except cohere.CohereError as e:
        logging.error(f"Cohere API error during embedding: {e}")
        return []
    except Exception as e:
        logging.error(f"An unexpected error occurred during embedding: {e}")
        return []

def create_collection(qdrant_client: QdrantClient, collection_name: str, vector_size: int = 1024):
    """
    Creates a Qdrant collection with specified parameters if it doesn't exist.
    Vector size is 1024 for Cohere's embed-multilingual-v3.0.
    """
    if qdrant_client is None:
        logging.error("Qdrant client not initialized.")
        return

    logging.info(f"Checking for collection '{collection_name}'...")
    try:
        collections = qdrant_client.get_collections().collections
        if collection_name not in [c.name for c in collections]:
            logging.info(f"Collection '{collection_name}' not found. Creating it...")
            qdrant_client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE),
            )
            logging.info(f"Collection '{collection_name}' created successfully.")
        else:
            logging.info(f"Collection '{collection_name}' already exists.")
    except Exception as e:
        logging.error(f"Error creating/checking Qdrant collection: {e}")

def save_chunk_to_qdrant(qdrant_client: QdrantClient, collection_name: str,
                         chunks: list[str], embeddings: list[list[float]], url: str):
    """
    Upserts embeddings with metadata into Qdrant.
    """
    if qdrant_client is None:
        logging.error("Qdrant client not initialized.")
        return
    if not chunks or not embeddings:
        logging.warning("No chunks or embeddings to save to Qdrant.")
        return
    if len(chunks) != len(embeddings):
        logging.error("Mismatch between number of chunks and embeddings. Skipping save to Qdrant.")
        return

    logging.info(f"Saving {len(embeddings)} embeddings to Qdrant collection '{collection_name}' for URL: {url}")
    points = []
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        points.append(
            models.PointStruct(
                id=str(uuid.uuid4()),  # Generate unique ID for each chunk
                vector=embedding,
                payload={
                    "url": url,
                    "content": chunk,
                    "chunk_index": i  # Useful for ordering if needed
                }
            )
        )
    try:
        qdrant_client.upsert(
            collection_name=collection_name,
            wait=True,
            points=points
        )
        logging.info(f"Successfully upserted {len(points)} points for URL: {url}")
    except Exception as e:
        logging.error(f"Error upserting points to Qdrant for URL {url}: {e}")

def main():
    """
    Main function to orchestrate the embedding generation and storage process.
    """
    global co, qdrant_client # pylint: disable=global-statement

    if not COHERE_API_KEY or not QDRANT_URL or not QDRANT_API_KEY or not DOCUSAURUS_BASE_URL:
        logging.error("Missing one or more required environment variables. Please check your .env file.")
        return

    try:
        co = cohere.Client(COHERE_API_KEY)
        qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
    except Exception as e:
        logging.error(f"Failed to initialize Cohere or Qdrant client: {e}")
        return

    report = {
        "total_urls_processed": 0,
        "total_chunks_embedded": 0,
        "total_embeddings_upserted": 0,
        "average_chunk_length": 0, # in characters
        "embedding_dimension": 0,
        "processed_pages": []
    }

    all_urls = get_all_urls(DOCUSAURUS_BASE_URL, SITEMAP_PATH)
    if not all_urls:
        logging.error("No URLs found to process. Exiting.")
        return

    # Assuming Cohere's embed-multilingual-v3.0 always returns 1024 dimensions
    vector_size = 1024
    create_collection(qdrant_client, QDRANT_COLLECTION_NAME, vector_size)

    total_chunk_lengths = 0
    processed_count = 0

    for url in all_urls:
        page_content = extract_text_from_url(url)
        if not page_content:
            logging.warning(f"Skipping URL {url} due to empty content.")
            continue

        chunks = chunk_text(page_content)
        if not chunks:
            logging.warning(f"Skipping URL {url} as no chunks were generated.")
            continue

        embeddings = embed_chunks(chunks)
        if not embeddings:
            logging.error(f"No embeddings generated for URL {url}. Skipping save to Qdrant.")
            continue
        
        # Verify embedding dimension if first successful embedding
        if report["embedding_dimension"] == 0 and embeddings:
            report["embedding_dimension"] = len(embeddings[0])

        save_chunk_to_qdrant(qdrant_client, QDRANT_COLLECTION_NAME, chunks, embeddings, url)

        # Update report statistics
        report["total_urls_processed"] += 1
        report["total_chunks_embedded"] += len(chunks)
        report["total_embeddings_upserted"] += len(embeddings)
        total_chunk_lengths += sum(len(c) for c in chunks)
        processed_count += 1
        report["processed_pages"].append({
            "url": url,
            "chunks_count": len(chunks),
            "embeddings_count": len(embeddings)
        })

    if processed_count > 0:
        report["average_chunk_length"] = total_chunk_lengths / report["total_chunks_embedded"] if report["total_chunks_embedded"] > 0 else 0

    # Save report to a JSON file
    report_filename = "embedding_report.json"
    with open(report_filename, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=4)
    logging.info(f"Embedding process complete. Report saved to {report_filename}")

if __name__ == "__main__":
    main()
