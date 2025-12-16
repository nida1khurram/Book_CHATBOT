// frontend/src/components/Chatbot/ChatInput.tsx

import React, { useState } from 'react';

interface ChatInputProps {
  currentInput: string;
  onInputChange: (text: string) => void;
  onSendMessage: (text: string) => void;
  isLoading: boolean;
  hasSelectedText: boolean;
}

const ChatInput: React.FC<ChatInputProps> = ({ currentInput, onInputChange, onSendMessage, isLoading, hasSelectedText }) => {
  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (currentInput.trim() && !isLoading) {
      onSendMessage(currentInput);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="chatbot-input p-2 border-t border-gray-200">
      {hasSelectedText && (
        <div className="text-xs text-green-600 mb-1 flex items-center">
          <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          Querying on selected text
        </div>
      )}
      <div className="flex">
        <input
          type="text"
          className="flex-1 border border-gray-300 rounded-l-md p-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
          placeholder="Ask a question..."
          value={currentInput}
          onChange={(e) => onInputChange(e.target.value)}
          disabled={isLoading}
        />
        <button
          type="submit"
          className="bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded-r-md disabled:opacity-50"
          disabled={isLoading}
        >
          {isLoading ? 'Sending...' : 'Send'}
        </button>
      </div>
    </form>
  );
};

export default ChatInput;
