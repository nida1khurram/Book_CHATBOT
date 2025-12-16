// frontend/src/theme/Root.tsx

import React, { useState, useEffect } from 'react';
import type { ReactNode } from 'react';
import Chatbot from '../components/Chatbot/Chatbot'; // Adjust path if needed

// Interface for selected text context
interface SelectedTextContext {
  text: string;
  url: string;
  section: string;
}

interface RootProps {
  children: ReactNode;
}

const Root = ({ children }: RootProps): JSX.Element => {
  const [selectedText, setSelectedText] = useState<SelectedTextContext | undefined>(undefined);

  // Function to determine the section from DOM traversal
  const getSectionFromSelection = (selection: Selection): string => {
    let node: ParentNode | null = selection.anchorNode;
    // Traverse up the DOM to find a heading or a Docusaurus content block
    while (node && node !== document.body) {
      if (node instanceof HTMLElement) {
        if (node.tagName.match(/^H[1-6]$/)) {
          return node.textContent || 'Unknown Section';
        }
        // Docusaurus content-specific identification
        if (node.id && node.id.startsWith('__docusaurus_') || node.classList.contains('markdown')) {
          // Attempt to find a heading within this block if available
          const heading = node.querySelector('h1, h2, h3, h4, h5, h6');
          if (heading) return heading.textContent || 'Unknown Section';
        }
      }
      node = node.parentNode;
    }
    return 'Page Content'; // Default if no specific section found
  };

  useEffect(() => {
    const handleMouseUp = () => {
      const selection = window.getSelection();
      if (selection && selection.toString().length > 0) {
        const text = selection.toString();
        const url = window.location.href;
        const section = getSectionFromSelection(selection);
        setSelectedText({ text, url, section });
      } else {
        setSelectedText(undefined); // Clear selection if nothing is selected
      }
    };

    document.addEventListener('mouseup', handleMouseUp);
    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, []);

  return (
    <>
      {children}
      <Chatbot
        initialSelectedText={selectedText?.text}
        initialSelectedTextSourceUrl={selectedText?.url}
        initialSelectedTextSourceSection={selectedText?.section}
      />
    </>
  );
};

export default Root;
