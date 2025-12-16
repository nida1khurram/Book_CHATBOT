import os
import logging
from fastapi import FastAPI, HTTPException, status
from dotenv import load_dotenv

from .models import AgentResponse, QueryRequest, SelectedTextQueryRequest
from .agent_service import RAGAgent

# Load environment variables
load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-3.5-turbo")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-pro")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = FastAPI(
    title="RAG Chatbot Agent API",
    description="API for RAG Chatbot Agent to answer questions based on book content.",
    version="1.0.0"
)

# Initialize RAGAgent
rag_agent: Optional[RAGAgent] = None

@app.on_event("startup")
async def startup_event():
    global rag_agent
    try:
        if not all([COHERE_API_KEY, QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION_NAME]):
            logging.critical("Missing one or more required environment variables for RAGAgent initialization (Cohere/Qdrant).")
            raise ValueError("Missing Cohere/Qdrant environment variables.")
        
        # Determine which LLM provider to use
        if OPENAI_API_KEY:
            logging.info("Initializing RAGAgent with OpenAI LLM.")
            rag_agent = RAGAgent(
                cohere_api_key=COHERE_API_KEY,
                qdrant_url=QDRANT_URL,
                qdrant_api_key=QDRANT_API_KEY,
                qdrant_collection_name=QDRANT_COLLECTION_NAME,
                openai_api_key=OPENAI_API_KEY,
                openai_model_name=OPENAI_MODEL_NAME
            )
        elif GEMINI_API_KEY:
            logging.info("Initializing RAGAgent with Gemini LLM.")
            rag_agent = RAGAgent(
                cohere_api_key=COHERE_API_KEY,
                qdrant_url=QDRANT_URL,
                qdrant_api_key=QDRANT_API_KEY,
                qdrant_collection_name=QDRANT_COLLECTION_NAME,
                gemini_api_key=GEMINI_API_KEY,
                gemini_model_name=GEMINI_MODEL_NAME
            )
        else:
            logging.critical("Neither OpenAI_API_KEY nor GEMINI_API_KEY provided. Cannot initialize RAGAgent.")
            raise ValueError("No LLM API key provided.")
            
        logging.info("RAGAgent initialized successfully during startup.")
    except Exception as e:
        logging.critical(f"Failed to initialize RAGAgent: {e}")
        # Depending on desired behavior, could exit or disable routes
        # For now, we'll let it raise and FastAPI will handle it if routes are called.

def get_rag_agent() -> RAGAgent:
    if rag_agent is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="RAG Agent not initialized. Check server logs for details."
        )
    return rag_agent


@app.post("/chat/query", response_model=AgentResponse, summary="Ask a general or filtered question")
async def chat_query(request: QueryRequest) -> AgentResponse:
    """
    Receives a natural language query and an optional filter to retrieve and generate a grounded answer.
    """
    current_rag_agent = get_rag_agent()
    try:
        response = await current_rag_agent.process_query(
            query_text=request.query,
            chapter_filter=request.chapter_filter,
            section_filter=request.section_filter
        )
        return response
    except Exception as e:
        logging.error(f"Error processing /chat/query request: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal error occurred while processing your query."
        )


@app.post("/chat/selected-text", response_model=AgentResponse, summary="Ask a question constrained by selected text")
async def chat_selected_text(request: SelectedTextQueryRequest) -> AgentResponse:
    """
    Receives a natural language query and user-selected text to generate an answer
    strictly grounded within the provided context.
    """
    current_rag_agent = get_rag_agent()
    try:
        response = await current_rag_agent.process_selected_text_query(
            request=request
        )
        return response
    except Exception as e:
        logging.error(f"Error processing /chat/selected-text request: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal error occurred while processing your selected text query."
        )