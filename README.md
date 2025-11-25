# FAQ Chatbot - PDF Question Answering System

A full-stack chatbot application that answers questions from PDF documents using LangChain and Groq's free LLM API. Features a FastAPI backend and Streamlit frontend with simple text splitting and keyword-based chunk retrieval.

![FAQ Chatbot Screenshot](uploads/screenshot.png)

## Features

- **PDF Processing**: Load and parse PDF documents
- **Text Chunking**: Split documents into manageable chunks for better processing
- **Smart Retrieval**: Simple keyword-based search to find relevant content
- **AI-Powered Answers**: Uses Groq's fast open-source models (Llama 3.1, Mixtral)
- **Free API**: No API costs - Groq provides free API access
- **Modern UI**: Clean Streamlit interface with chat history
- **REST API**: FastAPI backend for flexible integration
- **No Vector DB**: Lightweight approach without RAG complexity

## Tech Stack

### Backend
- **FastAPI**: Modern REST API framework
- **LangChain**: LLM orchestration and prompt management
- **Groq**: FREE ultra-fast LLM API (Llama 3, Mixtral, Gemma)
- **PyPDF**: PDF text extraction
- **Python 3.8+**

### Frontend
- **Streamlit**: Interactive web UI
- **Requests**: HTTP client for API calls

## Project Structure

```
faq-chatbot/
├── backend/
│   ├── pdf_loader.py       # PDF loading and text splitting
│   ├── qa_chain.py          # LLM chain and prompt templates
│   ├── main.py              # FastAPI server
│   └── requirements.txt     # Backend dependencies
├── frontend/
│   ├── app.py               # Streamlit UI
│   └── requirements.txt     # Frontend dependencies
├── uploads/                 # PDF upload directory
├── venv/                    # Virtual environment
├── requirements.txt         # All project dependencies
├── .env.example             # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Installation & Setup

### 1. Clone or Navigate to the Project

```bash
cd d:\faq-chatbot
```

### 2. Set Up Virtual Environment

The virtual environment is already created. Activate it:

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

### 3. Install Dependencies

All dependencies are already installed. If you need to reinstall:

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

Create a `.env` file from the template:

```bash
copy .env.example .env
```

Edit `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_actual_api_key_here
MODEL_NAME=llama3-8b-8192
TEMPERATURE=0.7
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

**Get your free Groq API key:** https://console.groq.com/keys

**Available Models:**
- `llama-3.1-8b-instant` - Meta's Llama 3.1 (fast, good quality)
- `llama-3.3-70b-versatile` - Llama 3.3 (better reasoning)
- `mixtral-8x7b-32768` - Mixtral (larger context, better reasoning)

## Usage

### Option 1: Run the Full Stack (Recommended)

**Terminal 1 - Start Backend:**
```bash
cd backend
python main.py
```

The backend API will start at `http://localhost:8000`

**Terminal 2 - Start Frontend:**
```bash
cd frontend
streamlit run app.py
```

The Streamlit UI will open in your browser at `http://localhost:8501`

### Option 2: Use the API Directly

Start the backend and use the REST API:

**Upload PDF:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@path/to/your/document.pdf"
```

**Ask Question:**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?", "top_k": 3}'
```

**Check Health:**
```bash
curl http://localhost:8000/health
```

## How It Works

### 1. PDF Loading
```python
# backend/pdf_loader.py
loader = PyPDFLoader("document.pdf")
pages = loader.load()
full_text = "\n\n".join([page.page_content for page in pages])
```

### 2. Text Splitting
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = text_splitter.split_text(full_text)
```

### 3. Keyword-Based Retrieval
```python
# Simple matching: count overlapping words
query_words = set(question.lower().split())
chunk_words = set(chunk.lower().split())
score = len(query_words.intersection(chunk_words))
```

### 4. LLM Answer Generation
```python
prompt = PromptTemplate(
    template="""You are a helpful assistant...
    Context: {context}
    Question: {question}
    Answer:"""
)
answer = llm_chain.run(context=relevant_chunks, question=question)
```

## Using the Streamlit Interface

1. **Upload PDF**: Click "Choose a PDF file" in the sidebar
2. **Process**: Click "Process PDF" to load and chunk the document
3. **Ask Questions**: Type your question in the chat input
4. **View Answers**: Get AI-generated responses based on document content
5. **Adjust Settings**: Change the number of context chunks (1-5)

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------||
| `GROQ_API_KEY` | Groq API key (FREE - required) | - |
| `MODEL_NAME` | Groq model to use | `llama3-8b-8192` |
| `TEMPERATURE` | Response creativity (0-1) | `0.7` |
| `CHUNK_SIZE` | Text chunk size in characters | `1000` |
| `CHUNK_OVERLAP` | Overlap between chunks | `200` |

### Chunk Configuration

Adjust chunk size based on your PDFs:
- **Small chunks (500)**: Better for precise answers
- **Large chunks (2000)**: Better for context-heavy questions
- **Overlap (200)**: Ensures continuity between chunks

## API Endpoints

### `GET /`
Root endpoint with API information

### `GET /health`
Health check and PDF status

### `POST /upload`
Upload and process a PDF file

**Request:**
- `file`: PDF file (multipart/form-data)

**Response:**
```json
{
  "message": "PDF uploaded and processed successfully",
  "filename": "document.pdf",
  "text_length": 15420,
  "chunks_count": 18,
  "status": "ready"
}
```

### `POST /ask`
Ask a question about the uploaded PDF

**Request:**
```json
{
  "question": "What is the main topic?",
  "top_k": 3
}
```

**Response:**
```json
{
  "question": "What is the main topic?",
  "answer": "The document discusses...",
  "chunks_used": 3
}
```

### `GET /chunks`
Get text chunks from the loaded PDF (first 5 as preview)

## Example Questions

- "What is the main topic of this document?"
- "Can you summarize the key points?"
- "What does the document say about [specific topic]?"
- "Are there any conclusions or recommendations?"
- "Who are the authors mentioned?"
- "What data or statistics are provided?"

## Troubleshooting

### Backend Not Starting
```bash
# Check if port 8000 is available
netstat -ano | findstr :8000

# Try a different port
uvicorn main:app --port 8001
```

### Groq API Errors
- Verify your API key is correct in `.env`
- Get a FREE key at: https://console.groq.com/keys
- Check rate limits (free tier: 30 requests/minute)
- Ensure you have access to the model

### PDF Processing Issues
- Ensure PDF is not encrypted or password-protected
- Check PDF contains extractable text (not just images)
- Try a smaller PDF first

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Workflow Diagram

```
1. User uploads PDF
   ↓
2. PDF text extracted (PyPDF)
   ↓
3. Text split into chunks (LangChain)
   ↓
4. User asks question
   ↓
5. Find relevant chunks (keyword search)
   ↓
6. Pass chunks + question to LLM
   ↓
7. Generate answer (Groq LLM)
   ↓
8. Display answer to user
```

## Future Enhancements

- [ ] Add vector database (Pinecone, Chroma) for better retrieval
- [ ] Support multiple PDF uploads
- [ ] Add conversation memory
- [ ] Export chat history
- [ ] Support other document formats (DOCX, TXT)
- [ ] Add authentication
- [ ] Deploy to cloud (Railway, Render, Vercel)

## Contributing

Feel free to fork this project and submit pull requests for improvements!

## License

MIT License - feel free to use this project for any purpose.

## Acknowledgments

- **LangChain**: For LLM orchestration framework
- **Groq**: For FREE ultra-fast LLM API access
- **Meta/Mistral/Google**: For open-source models (Llama, Mixtral, Gemma)
- **Streamlit**: For rapid UI development
- **FastAPI**: For modern API framework

## Support

If you encounter any issues:

1. Check the troubleshooting section
2. Verify all environment variables are set
3. Ensure dependencies are installed correctly
4. Check the terminal for error messages

---

Built using LangChain, Groq API, FastAPI, and Streamlit.
