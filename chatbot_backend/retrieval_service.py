import os
import time
import logging
from typing import List, Dict, Optional

import cohere
from qdrant_client import QdrantClient, models

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RetrievalService:
    """
    Service for retrieving relevant text chunks from Qdrant Cloud based on user queries.
    """
    def __init__(self, cohere_client: cohere.Client, qdrant_client: QdrantClient, collection_name: str):
        self.cohere_client = cohere_client
        self.qdrant_client = qdrant_client
        self.collection_name = collection_name
        self._ensure_qdrant_connection()
        logging.info(f"RetrievalService initialized for collection: {self.collection_name}")

    def _ensure_qdrant_connection(self):
        """
        Ensures connection to Qdrant and checks if the collection exists.
        """
        try:
            # Check if the collection exists
            self.qdrant_client.get_collection(collection_name=self.collection_name)
            logging.info(f"Successfully connected to Qdrant collection: {self.collection_name}")
        except Exception as e:
            logging.error(f"Failed to connect to Qdrant collection '{self.collection_name}': {e}")
            raise ConnectionError(f"Qdrant collection '{self.collection_name}' not accessible.")

    def _generate_query_embedding(self, query: str) -> List[float]:
        """
        Generates an embedding for the input query using the Cohere API.
        """
        try:
            response = self.cohere_client.embed(
                texts=[query],
                model="embed-multilingual-v3.0",
                input_type="search_query" # Important for query embeddings
            )
            return response.embeddings[0]
        except cohere.CohereError as e:
            logging.error(f"Cohere API error during query embedding: {e}")
            raise
        except Exception as e:
            logging.error(f"An unexpected error occurred during query embedding: {e}")
            raise

    def retrieve_chunks(
        self,
        query: str,
        top_k: int = 5,
        filters: Optional[models.Filter] = None
    ) -> List[Dict]:
        """
        Retrieves the most relevant text chunks from the Qdrant Cloud vector database
        based on a natural language query.

        Args:
            query (str): The natural language query string from the user.
            top_k (int): The number of top relevant chunks to retrieve. Defaults to 5.
            filters (Optional[models.Filter]): Qdrant-compatible filter conditions to narrow
                                                down the search (e.g., for scoped retrieval).

        Returns:
            List[Dict]: A list of dictionaries, each representing a retrieved chunk.
                        Each dictionary contains:
                        - 'content' (str): The raw text of the chunk.
                        - 'url' (str): The source URL of the chunk.
                        - 'section' (str): The section identifier of the chunk.
                        - 'score' (float): The relevance score from Qdrant.
                        - 'chunk_id' (str): The unique ID of this chunk in Qdrant.
        """
        start_time = time.time()
        try:
            query_embedding = self._generate_query_embedding(query)

            search_result = self.qdrant_client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                query_filter=filters,
                limit=top_k,
                with_payload=True # Ensure payload is returned
            )

            retrieved_chunks = []
            for hit in search_result:
                payload = hit.payload
                retrieved_chunks.append({
                    "content": payload.get("content", ""),
                    "url": payload.get("url", ""),
                    "section": payload.get("section", ""), # Assumed to be in payload from Spec 1
                    "score": hit.score,
                    "chunk_id": str(hit.id) # Convert UUID to string
                })
            
            latency_ms = (time.time() - start_time) * 1000
            logging.info(f"Query '{query}' retrieved {len(retrieved_chunks)} chunks in {latency_ms:.2f}ms. Top score: {retrieved_chunks[0]['score'] if retrieved_chunks else 'N/A'}")
            
            return retrieved_chunks

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            logging.error(f"Error during retrieval for query '{query}' after {latency_ms:.2f}ms: {e}")
            return []

if __name__ == "__main__":
    # Example usage (for manual testing)
    from dotenv import load_dotenv
    from qdrant_client.models import Filter, FieldCondition, MatchValue

    load_dotenv() # Load env vars from .env

    COHERE_API_KEY = os.getenv("COHERE_API_KEY")
    QDRANT_URL = os.getenv("QDRANT_URL")
    QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
    QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")

    if not all([COHERE_API_KEY, QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION_NAME]):
        logging.error("Missing one or more required environment variables.")
        exit(1)

    cohere_client_instance = cohere.Client(COHERE_API_KEY)
    qdrant_client_instance = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

    try:
        retrieval_service = RetrievalService(
            cohere_client=cohere_client_instance,
            qdrant_client=qdrant_client_instance,
            collection_name=QDRANT_COLLECTION_NAME
        )

        # Basic Retrieval
        print("\n--- Basic Retrieval ---")
        query_text = "What is a neural network?"
        results = retrieval_service.retrieve_chunks(query_text, top_k=3)
        if results:
            for i, res in enumerate(results):
                print(f"Result {i+1} (Score: {res['score']:.4f}):")
                print(f"  URL: {res['url']}")
                print(f"  Section: {res['section']}")
                print(f"  Content: {res['content'][:150]}...")
                print("-" * 20)
        else:
            print("No results found.")

        # Scoped Retrieval Example
        print("\n--- Scoped Retrieval (e.g., within a specific URL pattern) ---")
        scoped_query_text = "How does deep learning relate to robotics?"
        
        # Example: Filter by URL containing 'module1'
        # Note: This assumes your 'url' payload key stores a path that can be filtered this way
        scoped_filters = models.Filter(
            must=[
                models.FieldCondition(
                    key="url",
                    text_match=models.TextMatch(text="module1") 
                )
            ]
        )
        # Note: Depending on your Qdrant payload structure, you might use:
        # models.FieldCondition(key="section", match=models.MatchValue(value="Introduction"))
        
        scoped_results = retrieval_service.retrieve_chunks(scoped_query_text, top_k=2, filters=scoped_filters)
        if scoped_results:
            for i, res in enumerate(scoped_results):
                print(f"Result {i+1} (Score: {res['score']:.4f}):")
                print(f"  URL: {res['url']}")
                print(f"  Section: {res['section']}")
                print(f"  Content: {res['content'][:150]}...")
                print("-" * 20)
        else:
            print("No scoped results found.")


    except ConnectionError as ce:
        logging.critical(f"Connection error: {ce}. Please ensure Qdrant is accessible and collection exists.")
    except Exception as e:
        logging.critical(f"An unhandled error occurred in main execution: {e}")
