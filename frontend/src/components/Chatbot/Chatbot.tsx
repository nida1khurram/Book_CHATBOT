// frontend/src/components/Chatbot/Chatbot.tsx

import React, { useState, useEffect } from 'react';
import { chatbotApiClient } from '../../api/chatbotApiClient'; // Adjust path as needed
import ChatInput from './ChatInput';
import ChatMessage from './ChatMessage';
import ChatToggle from './ChatToggle';
import type { AgentResponse, Source, SelectedTextQueryRequest } from '../../api/chatbotApiClient';

interface ChatMessageData {
  id: string;
  type: 'user' | 'agent';
  text: string;
  sources?: Source[];
}

interface ChatbotProps {
  initialSelectedText?: string;
  initialSelectedTextSourceUrl?: string;
  initialSelectedTextSourceSection?: string;
}

const Chatbot: React.FC<ChatbotProps> = ({
  initialSelectedText,
  initialSelectedTextSourceUrl,
  initialSelectedTextSourceSection,
}) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<ChatMessageData[]>([]);
  const [currentInput, setCurrentInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (initialSelectedText && isOpen) {
      // Pre-fill input with selected text if available and chatbot opens
      // Or, better, ask the user if they want to query based on this text
      // For simplicity, we'll just log it for now and let user type
      console.log('Initial Selected Text:', initialSelectedText);
    }
  }, [initialSelectedText, isOpen]);


  const handleSendMessage = async (messageText: string) => {
    if (!messageText.trim()) return;

    setError(null);
    setIsLoading(true);
    setCurrentInput('');

    const newUserMessage: ChatMessageData = {
      id: Date.now().toString() + '-user',
      type: 'user',
      text: messageText,
    };
    setMessages((prevMessages) => [...prevMessages, newUserMessage]);

    try {
      let response: AgentResponse;
      if (initialSelectedText && initialSelectedTextSourceUrl) {
        // Use selected text query endpoint
        const request: SelectedTextQueryRequest = {
          query: messageText,
          selected_text: initialSelectedText,
          selected_text_source_url: initialSelectedTextSourceUrl,
          selected_text_source_section: initialSelectedTextSourceSection,
        };
        response = await chatbotApiClient.chatSelectedText(request);
      } else {
        // Use general query endpoint
        response = await chatbotApiClient.chatQuery({ query: messageText });
      }

      const newAgentMessage: ChatMessageData = {
        id: Date.now().toString() + '-agent',
        type: 'agent',
        text: response.answer,
        sources: response.sources,
      };
      setMessages((prevMessages) => [...prevMessages, newAgentMessage]);
    } catch (err) {
      console.error('Chatbot API error:', err);
      setError('Failed to get a response from the chatbot. Please try again later.');
      setMessages((prevMessages) => [
        ...prevMessages,
        {
          id: Date.now().toString() + '-error',
          type: 'agent',
          text: 'Sorry, I encountered an error. Please try again.',
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      <ChatToggle isOpen={isOpen} onToggle={() => setIsOpen(!isOpen)} />
      {isOpen && (
        <div className="chatbot-container fixed bottom-4 right-4 w-80 h-96 bg-white shadow-lg rounded-lg flex flex-col z-50">
          <div className="chatbot-header bg-primary text-white p-2 rounded-t-lg flex justify-between items-center">
            <h3 className="text-lg font-bold">RAG Chatbot</h3>
            <button onClick={() => setIsOpen(false)} className="text-white text-xl">
              &times;
            </button>
          </div>
          <div className="chatbot-messages flex-1 p-2 overflow-y-auto">
            {messages.map((msg) => (
              <ChatMessage key={msg.id} type={msg.type} text={msg.text} sources={msg.sources} />
            ))}
            {isLoading && <ChatMessage type="agent" text="Thinking..." />}
            {error && <ChatMessage type="agent" text={`Error: ${error}`} />}
          </div>
          <ChatInput
            currentInput={currentInput}
            onInputChange={setCurrentInput}
            onSendMessage={handleSendMessage}
            isLoading={isLoading}
            hasSelectedText={!!initialSelectedText}
          />
        </div>
      )}
    </>
  );
};

export default Chatbot;
