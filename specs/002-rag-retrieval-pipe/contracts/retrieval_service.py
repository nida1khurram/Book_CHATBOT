# contracts/retrieval_service.py

from typing import List, Dict, Optional
from qdrant_client.models import Filter

class RetrievalServiceContract:
    """
    Defines the contract for the RAG Chatbot Retrieval Service.
    """

    def retrieve_chunks(
        self,
        query: str,
        top_k: int = 5,
        filters: Optional[Filter] = None
    ) -> List[Dict]:
        """
        Retrieves the most relevant text chunks from the Qdrant Cloud vector database
        based on a natural language query.

        Args:
            query (str): The natural language query string from the user.
            top_k (int): The number of top relevant chunks to retrieve. Defaults to 5.
            filters (Optional[Filter]): Qdrant-compatible filter conditions to narrow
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
        pass # This is a contract, not an implementation

