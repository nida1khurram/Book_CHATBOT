# contracts/main_api.py

from typing import List, Optional, Dict
from pydantic import BaseModel, Field

# --- Request Models ---

class QueryRequest(BaseModel):
    """
    Request model for a general or filtered question to the RAG Agent.
    """
    query: str = Field(..., description="The user's natural language question.")
    chapter_filter: Optional[str] = Field(
        None, description="An optional filter to constrain retrieval to a specific chapter (e.g., 'module1_chapter1')."
    )
    section_filter: Optional[str] = Field(
        None, description="An optional filter to constrain retrieval to a specific section (e.g., 'Introduction to RL')."
    )

class SelectedTextQueryRequest(BaseModel):
    """
    Request model for a question constrained by a user-selected text snippet.
    """
    query: str = Field(..., description="The user's natural language question about the selected text.")
    selected_text: str = Field(..., description="The text snippet selected by the user.")
    selected_text_source_url: Optional[str] = Field(
        None, description="The URL of the page where the text was selected, for context filtering."
    )
    selected_text_source_section: Optional[str] = Field(
        None, description="The section within the page where the text was selected, for context filtering."
    )

# --- Response Models ---

class Source(BaseModel):
    """
    Represents a single source document (retrieved chunk) that contributed to the agent's answer.
    """
    url: str = Field(..., description="The URL of the source page.")
    section: str = Field(..., description="The section identifier within the source page.")
    content_snippet: str = Field(..., description="A short snippet from the retrieved chunk for context.")
    chunk_id: str = Field(..., description="The unique ID of this specific chunk in the Qdrant collection.")

class AgentResponse(BaseModel):
    """
    The standard response format from the RAG Agent API.
    """
    answer: str = Field(..., description="The LLM-generated grounded answer to the user's query.")
    sources: List[Source] = Field(..., description="A list of source documents used to generate the answer.")
    retrieval_count: int = Field(..., description="The number of text chunks retrieved by the Spec 2 pipeline.")

# --- FastAPI Endpoint Signatures (for documentation purposes) ---

# from fastapi import FastAPI, Depends, HTTPException, status
# from agent_service import RAGAgent # Assuming agent_service.py exists

# app = FastAPI(
#     title="RAG Chatbot Agent API",
#     description="API for RAG Chatbot Agent to answer questions based on book content.",
#     version="1.0.0"
# )

# @app.post("/chat/query", response_model=AgentResponse, summary="Ask a general or filtered question")
# async def chat_query(request: QueryRequest) -> AgentResponse:
#     """
#     Receives a natural language query and an optional filter to retrieve and generate a grounded answer.
#     """
#     # This is a contract, actual implementation will be in api.py
#     pass

# @app.post("/chat/selected-text", response_model=AgentResponse, summary="Ask a question constrained by selected text")
# async def chat_selected_text(request: SelectedTextQueryRequest) -> AgentResponse:
#     """
#     Receives a natural language query and user-selected text to generate an answer
#     strictly grounded within the provided context.
#     """
#     # This is a contract, actual implementation will be in api.py
#     pass
