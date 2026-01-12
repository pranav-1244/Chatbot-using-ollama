# Local Chatbot with Ollama - Setup Guide

A complete local chatbot system that uses your text files as a knowledge base, powered by Ollama AI running entirely on your machine.

## 📋 Prerequisites

- WSL2 (Windows Subsystem for Linux)
- Python 3.8 or higher
- Ollama installed

## 🚀 Step-by-Step Setup

### 1. Install Ollama on WSL

Open your WSL terminal and run:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Download an AI Model

Download Llama 3.2 (recommended, ~2GB):

```bash
ollama pull llama3.2
```

Alternative models you can try:
- `ollama pull llama3.2:1b` (smaller, faster, 1.3GB)
- `ollama pull mistral` (7B model, good quality)
- `ollama pull phi3` (3.8B, balanced)

### 3. Create Project Structure

```bash
mkdir -p chatbot-project/{backend/{knowledge_base,services,models},frontend}
cd chatbot-project
```

### 4. Create the Files

Create these files with the content from the artifacts:

**Backend files:**
- `backend/main.py`
- `backend/services/file_processor.py`
- `backend/services/chatbot.py`
- `backend/requirements.txt`

**Frontend file:**
- `frontend/index.html`

Create empty `__init__.py` files:
```bash
touch backend/services/__init__.py
touch backend/models/__init__.py
```

### 5. Install Python Dependencies

```bash
cd backend
pip3 install -r requirements.txt
```

### 6. Start Ollama (in a separate terminal)

```bash
ollama serve
```

Keep this running in the background.

### 7. Start the Backend Server (in another terminal)

```bash
cd chatbot-project/backend
python3 main.py
```

The API will be available at `http://localhost:8000`

### 8. Open the Frontend

Simply open the `frontend/index.html` file in your browser:

```bash
# From WSL, you can open it with:
explorer.exe frontend/index.html
```

Or navigate to: `file:///path/to/chatbot-project/frontend/index.html`

## 📖 How to Use

1. **Upload Documents**: Click "Upload Text File" and select `.txt` files
2. **Ask Questions**: Type your question in the chat input and press Enter
3. **Get Answers**: The AI will answer based on your uploaded documents

## 🧪 Testing

Create a sample text file to test:

```bash
cat > backend/knowledge_base/sample.txt << 'EOF'
# Company Policy Document

## Working Hours
Our standard working hours are Monday to Friday, 9 AM to 5 PM.
Employees can request flexible working arrangements.

## Remote Work
Remote work is allowed up to 3 days per week.
All remote workers must be available during core hours (10 AM - 3 PM).

## Leave Policy
Annual leave: 25 days per year
Sick leave: 10 days per year
Parental leave: 16 weeks paid leave
EOF
```

Then ask questions like:
- "What are the working hours?"
- "How many remote work days are allowed?"
- "What's the annual leave policy?"

## 🔧 Configuration

To change the AI model, edit `backend/services/chatbot.py`:

```python
def __init__(self, model: str = "llama3.2"):  # Change this to your preferred model
```

## ❗ Troubleshooting

**"Ollama not running" error:**
- Make sure you ran `ollama serve` in a separate terminal
- Check if Ollama is running: `curl http://localhost:11434/api/tags`

**Slow responses:**
- First query is always slower (model loading)
- Try a smaller model like `llama3.2:1b`
- Ensure your WSL has enough RAM allocated

**Connection refused:**
- Check if the backend is running on port 8000
- Try accessing: `http://localhost:8000/health`

**CORS errors:**
- Make sure the API URL in `frontend/index.html` matches your backend
- The default is `http://localhost:8000`

## 📁 Project Structure

```
chatbot-project/
├── backend/
│   ├── main.py                    # FastAPI server
│   ├── requirements.txt           # Python dependencies
│   ├── knowledge_base/            # Place your .txt files here
│   │   └── sample.txt
│   ├── services/
│   │   ├── __init__.py
│   │   ├── file_processor.py     # Document processing
│   │   └── chatbot.py            # Ollama integration
│   └── models/
│       └── __init__.py
└── frontend/
    └── index.html                 # Web interface
```

## 🎯 Features

- ✅ Completely local and free
- ✅ No API keys needed
- ✅ Privacy-focused (data never leaves your machine)
- ✅ Upload multiple text files
- ✅ Context-aware answers
- ✅ Source attribution
- ✅ Clean, modern UI
- ✅ Real-time status indicators

## 🚀 Next Steps

- Add PDF support (use `PyPDF2` library)
- Implement embeddings for better search (use `sentence-transformers`)
- Add conversation history
- Support for more file formats (DOCX, MD, etc.)
- Deploy with Docker for easier setup

## 📝 License

Free to use for personal and commercial projects!