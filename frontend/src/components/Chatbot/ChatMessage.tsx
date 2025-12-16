// frontend/src/components/Chatbot/ChatMessage.tsx

import React from 'react';
import type { Source } from '../../api/chatbotApiClient'; // Adjust path as needed

interface ChatMessageProps {
  type: 'user' | 'agent';
  text: string;
  sources?: Source[];
}

const ChatMessage: React.FC<ChatMessageProps> = ({ type, text, sources }) => {
  const isUser = type === 'user';
  const messageClasses = isUser
    ? 'bg-blue-500 text-white self-end'
    : 'bg-gray-200 text-gray-800 self-start';
  const alignmentClasses = isUser ? 'items-end' : 'items-start';

  return (
    <div className={`flex flex-col ${alignmentClasses} mb-2`}>
      <div className={`px-3 py-2 rounded-lg max-w-[80%] ${messageClasses}`}>
        {text}
      </div>
      {sources && sources.length > 0 && !isUser && (
        <div className="text-xs text-gray-600 mt-1 max-w-[80%]">
          <strong>Sources:</strong>
          <ul className="list-disc pl-4">
            {sources.map((source, index) => (
              <li key={index}>
                <a href={source.url} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">
                  {source.section || source.url}
                </a>
                {source.content_snippet && ` ("${source.content_snippet.substring(0, 50)}...")`}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ChatMessage;
