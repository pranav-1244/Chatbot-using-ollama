import requests
import json
from typing import List, Dict

class Chatbot:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.ollama_url = "http://localhost:11434/api/generate"
    
    def check_ollama_status(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=40)
            return response.status_code == 200
        except:
            return False
    
    def get_answer(self, question: str, context: List[Dict]) -> str:
        """Generate answer using Ollama with context from knowledge base"""
        
        # Combine context
        context_text = "\n\n".join([doc['content'] for doc in context])
        
        # Create prompt
        prompt = f"""Based on the following information from the knowledge base, please answer the question. If the information provided doesn't contain the answer, say so clearly.

Knowledge Base Context:
{context_text}

Question: {question}

Answer: """
        
        try:
            # Call Ollama API
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9
                    }
                },
                timeout=120 
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', 'No response generated')
            else:
                return f"Error: Unable to get response from Ollama (Status: {response.status_code})"
        
        except requests.exceptions.Timeout:
            return "Error: Request timed out. The model might be taking too long to respond."
        except requests.exceptions.ConnectionError:
            return "Error: Cannot connect to Ollama. Please make sure Ollama is running (run 'ollama serve' in terminal)."
        except Exception as e:
            return f"Error: {str(e)}"