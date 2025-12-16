// specs/004-rag-frontend-integration/contracts/chatbot_api_client.ts

// --- Data Models (mirroring backend Pydantic models) ---

export interface Source {
  url: string;
  section: string;
  content_snippet: string;
  chunk_id: string;
}

export interface AgentResponse {
  answer: string;
  sources: Source[];
  retrieval_count: number;
}

export interface QueryRequest {
  query: string;
  chapter_filter?: string | null;
  section_filter?: string | null;
}

export interface SelectedTextQueryRequest {
  query: string;
  selected_text: string;
  selected_text_source_url?: string | null;
  selected_text_source_section?: string | null;
}

// --- API Client Interface ---

export interface ChatbotApiClient {
  /**
   * Sends a general or filtered question to the RAG Agent.
   * @param request The query details.
   * @returns A promise resolving to the agent's response.
   */
  chatQuery(request: QueryRequest): Promise<AgentResponse>;

  /**
   * Sends a question constrained by a user-selected text snippet to the RAG Agent.
   * @param request The selected text query details.
   * @returns A promise resolving to the agent's response.
   */
  chatSelectedText(request: SelectedTextQueryRequest): Promise<AgentResponse>;
}

// --- Example Implementation (using fetch or axios) ---
/*
import axios from 'axios';

class AxiosChatbotApiClient implements ChatbotApiClient {
  private baseURL: string;

  constructor(baseURL: string) {
    this.baseURL = baseURL;
  }

  async chatQuery(request: QueryRequest): Promise<AgentResponse> {
    const response = await axios.post<AgentResponse>(`${this.baseURL}/chat/query`, request);
    return response.data;
  }

  async chatSelectedText(request: SelectedTextQueryRequest): Promise<AgentResponse> {
    const response = await axios.post<AgentResponse>(`${this.baseURL}/chat/selected-text`, request);
    return response.data;
  }
}

// Usage in frontend component:
// const apiClient = new AxiosChatbotApiClient(process.env.DOCUSAURUS_CHATBOT_API_URL || 'http://localhost:8000');
// const response = await apiClient.chatQuery({ query: "What is React?" });
*/
