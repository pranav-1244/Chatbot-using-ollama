from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
from services.file_processor import FileProcessor
from services.chatbot import Chatbot

app = FastAPI(title="Local Chatbot API")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
file_processor = FileProcessor()
chatbot = Chatbot()

# Models
class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    sources: list[str]

@app.on_event("startup")
async def startup_event():
    """Load knowledge base on startup"""
    knowledge_dir = "knowledge_base"
    if os.path.exists(knowledge_dir):
        file_processor.load_knowledge_base(knowledge_dir)
        print(f"✓ Loaded knowledge base from {knowledge_dir}")
    else:
        os.makedirs(knowledge_dir)
        print(f"✓ Created knowledge base directory: {knowledge_dir}")

@app.get("/")
async def root():
    return {"message": "Chatbot API is running", "status": "online"}

@app.get("/health")
async def health_check():
    """Check if Ollama is running"""
    is_healthy = chatbot.check_ollama_status()
    if not is_healthy:
        raise HTTPException(status_code=503, detail="Ollama is not running. Please start Ollama.")
    return {"status": "healthy", "ollama": "connected"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload a text file to the knowledge base"""
    if not file.filename.endswith('.txt'):
        raise HTTPException(status_code=400, detail="Only .txt files are allowed")
    
    file_path = os.path.join("knowledge_base", file.filename)
    
    # Save file
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Process and add to knowledge base
    file_processor.add_document(file_path)
    
    return {"message": f"File {file.filename} uploaded successfully", "filename": file.filename}

@app.post("/query", response_model=QueryResponse)
async def query_chatbot(request: QueryRequest):
    """Ask a question to the chatbot"""
    if not file_processor.documents:
        raise HTTPException(status_code=400, detail="No knowledge base loaded. Please upload documents first.")
    
    # Get relevant context from knowledge base
    context = file_processor.get_relevant_context(request.question)
    
    if not context:
        return QueryResponse(
            answer="I couldn't find relevant information in the knowledge base to answer your question.",
            sources=[]
        )
    
    # Get answer from chatbot
    answer = chatbot.get_answer(request.question, context)
    
    # Extract source files
    sources = list(set([doc['source'] for doc in context]))
    
    return QueryResponse(answer=answer, sources=sources)

@app.get("/documents")
async def list_documents():
    """List all documents in the knowledge base"""
    return {
        "count": len(file_processor.documents),
        "documents": [doc['source'] for doc in file_processor.documents]
    }

@app.delete("/documents")
async def clear_knowledge_base():
    """Clear all documents from knowledge base"""
    file_processor.clear()
    return {"message": "Knowledge base cleared"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8041)