import os
import logging
import time
from typing import List, Dict, Optional, Any

import cohere
from qdrant_client import QdrantClient, models

# Conditional imports for LLM providers
try:
    from openai import OpenAI
    from openai_agents import OpenAIAgent, Tool, AgentContext
except ImportError:
    OpenAI = None
    OpenAIAgent = None
    Tool = None
    AgentContext = None
    logging.warning("OpenAI or openai-agents not installed. OpenAI LLM capabilities will be unavailable.")

try:
    import google.generativeai as genai
    from google.generativeai.types import GenerationConfig
except ImportError:
    genai = None
    GenerationConfig = None
    logging.warning("google-generativeai not installed. Gemini LLM capabilities will be unavailable.")


from .retrieval_service import RetrievalService
from .models import Source, AgentResponse, QueryRequest, SelectedTextQueryRequest

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RAGAgent:
    """
    RAG Agent orchestrates retrieval and LLM interaction to answer questions
    grounded in book content. Supports both OpenAI and Gemini LLMs.
    """
    def __init__(self,
                 cohere_api_key: str,
                 qdrant_url: str,
                 qdrant_api_key: str,
                 qdrant_collection_name: str,
                 openai_api_key: Optional[str] = None,
                 openai_model_name: str = "gpt-3.5-turbo",
                 gemini_api_key: Optional[str] = None,
                 gemini_model_name: str = "gemini-pro"):
        
        self.cohere_client = cohere.Client(cohere_api_key)
        self.qdrant_client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)
        self.qdrant_collection_name = qdrant_collection_name

        self.retrieval_service = RetrievalService(
            cohere_client=self.cohere_client,
            qdrant_client=self.qdrant_client,
            collection_name=self.qdrant_collection_name
        )

        self.llm_provider = None
        self.openai_agent = None
        self.gemini_model = None

        if openai_api_key and OpenAI and OpenAIAgent:
            self.llm_provider = "openai"
            self.openai_client = OpenAI(api_key=openai_api_key)
            self.openai_model_name = openai_model_name
            logging.info(f"Using OpenAI LLM with model: {self.openai_model_name}")

            # Define the retrieval tool for OpenAI Agent
            self.retrieval_tool = Tool(
                name="retrieve_book_content",
                description="Retrieves relevant text chunks from the book based on a user query.",
                parameters={
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "The user's question or keywords."},
                        "top_k": {"type": "integer", "description": "Number of top relevant chunks to retrieve (default 5)."},
                        "filters": {"type": "object", "description": "Qdrant-compatible filter conditions (e.g., {'must': [{'key': 'url', 'match': {'text': 'module1'}}])."}
                    },
                    "required": ["query"]
                },
                func=self._call_retrieval_tool
            )

            self.openai_agent = OpenAIAgent(
                openai_client=self.openai_client,
                model=self.openai_model_name,
                tools=[self.retrieval_tool],
                system_prompt=self._get_system_prompt()
            )
        elif gemini_api_key and genai:
            self.llm_provider = "gemini"
            genai.configure(api_key=gemini_api_key)
            self.gemini_model_name = gemini_model_name
            self.gemini_model = genai.GenerativeModel(self.gemini_model_name)
            logging.info(f"Using Gemini LLM with model: {self.gemini_model_name}")
        else:
            raise ValueError("No valid LLM API key (OpenAI or Gemini) provided or required libraries not installed.")
        
        logging.info("RAGAgent initialized successfully.")

    def _get_system_prompt(self) -> str:
        """
        Defines the system prompt for the LLM, emphasizing strict grounding rules.
        """
        return (
            "You are a helpful AI assistant specialized in answering questions about a technical book. "
            "Your primary goal is to provide accurate answers strictly grounded ONLY in the retrieved content provided to you. "
            "Do NOT use any outside knowledge. If the retrieved content does not contain enough information to answer the question, "
            "explicitly state that you cannot answer based on the provided information. "
            "Always cite your sources by referencing the URL and section from the retrieved content. "
            "Be concise and directly answer the question."
        )

    def _call_retrieval_tool(self, query: str, top_k: int = 5, filters: Optional[Dict] = None) -> List[Dict]:
        """
        Internal function to call the RetrievalService.retrieve_chunks and adapt its output for the Agent.
        """
        qdrant_filter = None
        if filters:
            try:
                qdrant_filter = models.Filter.model_validate(filters) # Use model_validate for Pydantic v2 compatibility
            except Exception as e:
                logging.warning(f"Could not parse filters: {filters}. Error: {e}")
                qdrant_filter = None

        results = self.retrieval_service.retrieve_chunks(query=query, top_k=top_k, filters=qdrant_filter)
        
        simplified_results = []
        for res in results:
            simplified_results.append({
                "content": res["content"],
                "url": res["url"],
                "section": res["section"]
            })
        logging.info(f"Retrieval tool called for query '{query}', returning {len(simplified_results)} results.")
        return simplified_results
    
    async def _generate_openai_response(self, context_message: str) -> str:
        """
        Generates a response using the OpenAI Agent.
        """
        if not self.openai_agent:
            raise RuntimeError("OpenAI Agent not initialized.")
        
        agent_context = AgentContext(messages=[{"role": "user", "content": context_message}])
        response = await self.openai_agent.generate(agent_context)
        return response.response.text

    async def _generate_gemini_response(self, context_message: str) -> str:
        """
        Generates a response using the Gemini LLM directly.
        """
        if not self.gemini_model:
            raise RuntimeError("Gemini model not initialized.")
        
        full_prompt = f"{self._get_system_prompt()}\n\n{context_message}"
        
        # Configure generation settings for strict grounding
        generation_config = GenerationConfig(
            temperature=0.0, # Lower temperature for less creativity, more factual
            top_p=0.95,
            top_k=40,
            max_output_tokens=1024,
            response_mime_type="text/plain" # Ensure plain text output
        )

        try:
            # Gemini's generate_content expects a list of parts, here a single string
            response = await self.gemini_model.generate_content(
                contents=[{"role": "user", "parts": [{"text": full_prompt}]}],
                generation_config=generation_config
            )
            # Access response text, handling potential multiple parts or safety settings
            if response.candidates:
                return response.candidates[0].content.parts[0].text
            else:
                logging.warning(f"Gemini generation returned no candidates: {response}")
                return "I couldn't generate a response based on the provided information."
        except Exception as e:
            logging.error(f"Error generating content with Gemini: {e}")
            raise


    async def process_query(self, query_text: str, chapter_filter: Optional[str] = None, section_filter: Optional[str] = None) -> AgentResponse:
        """
        Processes a general or filtered user query using the RAG Agent.
        """
        qdrant_filters = None
        filter_conditions = []

        if chapter_filter:
            filter_conditions.append(models.FieldCondition(
                key="url", text_match=models.TextMatch(text=chapter_filter)
            ))
        if section_filter:
            filter_conditions.append(models.FieldCondition(
                key="section", text_match=models.TextMatch(text=section_filter)
            ))

        if filter_conditions:
            qdrant_filters = models.Filter(must=filter_conditions)

        context_message = f"User query: {query_text}"
        
        retrieved_chunks_raw = self.retrieval_service.retrieve_chunks(
            query=query_text,
            top_k=5, # Using default top_k, can be made configurable
            filters=qdrant_filters
        )
        retrieval_count = len(retrieved_chunks_raw)
        
        if not retrieved_chunks_raw:
            return AgentResponse(
                answer="I couldn't find relevant information in the book to answer your question.",
                sources=[],
                retrieval_count=0
            )

        retrieved_content_for_llm = [
            f"Source: {c['url']} Section: {c['section']}\nContent: {c['content']}" 
            for c in retrieved_chunks_raw
        ]
        context_message += "\n\nRetrieved context:\n" + "\n".join(retrieved_content_for_llm)

        sources_for_api = [
            Source(url=c['url'], section=c['section'], content_snippet=c['content'][:100], chunk_id=c['chunk_id'])
            for c in retrieved_chunks_raw
        ]

        try:
            if self.llm_provider == "openai":
                answer = await self._generate_openai_response(context_message)
            elif self.llm_provider == "gemini":
                answer = await self._generate_gemini_response(context_message)
            else:
                answer = "LLM provider not configured."

            return AgentResponse(
                answer=answer,
                sources=sources_for_api,
                retrieval_count=retrieval_count
            )
        except Exception as e:
            logging.error(f"Error processing query with RAG Agent: {e}")
            return AgentResponse(
                answer="An error occurred while processing your request.",
                sources=[],
                retrieval_count=0
            )

    async def process_selected_text_query(self, request: SelectedTextQueryRequest) -> AgentResponse:
        """
        Processes a user query constrained by selected text.
        """
        context_message = f"User query: {request.query}\n\nUser selected text: {request.selected_text}"
        sources_for_api = []
        retrieval_count = 0

        qdrant_filters = None
        filter_conditions = []

        if request.selected_text_source_url:
            filter_conditions.append(models.FieldCondition(
                key="url", text_match=models.TextMatch(text=request.selected_text_source_url)
            ))
        if request.selected_text_source_section:
            filter_conditions.append(models.FieldCondition(
                key="section", text_match=models.TextMatch(text=request.selected_text_source_section)
            ))
        
        if filter_conditions:
            qdrant_filters = models.Filter(must=filter_conditions)
            
            logging.info(f"Performing filtered retrieval for selected text query with filters: {qdrant_filters}")
            retrieved_chunks_raw = self.retrieval_service.retrieve_chunks(
                query=request.query, # Use user's query for embedding search
                top_k=3, # Retrieve fewer chunks to prioritize selected text
                filters=qdrant_filters
            )
            retrieval_count = len(retrieved_chunks_raw)
            retrieved_content_for_llm = [f"Source: {c['url']} Section: {c['section']}\nContent: {c['content']}" for c in retrieved_chunks_raw]
            
            sources_for_api = [
                Source(url=c['url'], section=c['section'], content_snippet=c['content'][:100], chunk_id=c['chunk_id'])
                for c in retrieved_chunks_raw
            ]
            
            context_message += "\n\nAdditional retrieved context (filtered by selected text source):"
            context_message += "\n".join(retrieved_content_for_llm)

        
        # If no additional chunks were retrieved, but selected_text was provided,
        # ensure it's still treated as a source.
        if retrieval_count == 0 and request.selected_text:
             sources_for_api.append(Source(
                 url=request.selected_text_source_url or "unknown",
                 section=request.selected_text_source_section or "Selected Text",
                 content_snippet=request.selected_text[:100],
                 chunk_id="selected-text"
             ))
             retrieval_count = 1 # At least 1 "chunk" from selected text


        try:
            if self.llm_provider == "openai":
                answer = await self._generate_openai_response(context_message)
            elif self.llm_provider == "gemini":
                answer = await self._generate_gemini_response(context_message)
            else:
                answer = "LLM provider not configured."

            if retrieval_count == 0 and not request.selected_text:
                 answer = "I couldn't find relevant information in the book to answer your question or from the selected text."


            return AgentResponse(
                answer=answer,
                sources=sources_for_api,
                retrieval_count=retrieval_count
            )
        except Exception as e:
            logging.error(f"Error processing selected text query with RAG Agent: {e}")
            return AgentResponse(
                answer="An error occurred while processing your request.",
                sources=[],
                retrieval_count=0
            )