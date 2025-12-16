// frontend/src/api/chatbotApiClient.ts

import axios from 'axios';
import { type } from 'os';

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

// --- Implementation ---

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

// Export a singleton instance or a factory function
const CHATBOT_API_BASE_URL = process.env.DOCUSAURUS_CHATBOT_API_URL || 'http://localhost:8000';
export const chatbotApiClient = new AxiosChatbotApiClient(CHATBOT_API_BASE_URL);
