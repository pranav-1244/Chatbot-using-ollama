import os
from typing import List, Dict
import re

class FileProcessor:
    def __init__(self):
        self.documents = []
    
    def load_knowledge_base(self, directory: str):
        """Load all text files from a directory"""
        for filename in os.listdir(directory):
            if filename.endswith('.txt'):
                filepath = os.path.join(directory, filename)
                self.add_document(filepath)
    
    def add_document(self, filepath: str):
        """Add a single document to the knowledge base"""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split into chunks (paragraphs)
        chunks = self._split_into_chunks(content)
        
        for chunk in chunks:
            self.documents.append({
                'source': os.path.basename(filepath),
                'content': chunk
            })
    
    def _split_into_chunks(self, text: str, chunk_size: int = 500) -> List[str]:
        """Split text into manageable chunks"""
        # Split by paragraphs first
        paragraphs = text.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            if len(current_chunk) + len(para) < chunk_size:
                current_chunk += para + "\n\n"
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = para + "\n\n"
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks if chunks else [text]
    
    def get_relevant_context(self, query: str, top_k: int = 3) -> List[Dict]:
        """Get most relevant document chunks for a query"""
        if not self.documents:
            return []
        
        # Simple keyword matching (you can enhance this with embeddings)
        query_words = set(re.findall(r'\w+', query.lower()))
        
        scored_docs = []
        for doc in self.documents:
            doc_words = set(re.findall(r'\w+', doc['content'].lower()))
            # Calculate overlap score
            overlap = len(query_words & doc_words)
            if overlap > 0:
                scored_docs.append((overlap, doc))
        
        # Sort by score and return top_k
        scored_docs.sort(reverse=True, key=lambda x: x[0])
        return [doc for score, doc in scored_docs[:top_k]]
    
    def clear(self):
        """Clear all documents from memory"""
        self.documents = []