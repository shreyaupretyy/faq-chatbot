"""
FastAPI Backend Server
REST API for PDF upload and question answering
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import shutil
from pathlib import Path
from dotenv import load_dotenv

from pdf_loader import PDFProcessor
from qa_chain import QAChain

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="FAQ Chatbot API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize processors
pdf_processor = None
qa_chain = None

# Upload directory
UPLOAD_DIR = Path("../uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class Question(BaseModel):
    """Question model"""
    question: str
    top_k: int = 3


class AnswerResponse(BaseModel):
    """Answer response model"""
    question: str
    answer: str
    chunks_used: int


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "FAQ Chatbot API",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/upload",
            "ask": "/ask",
            "health": "/health"
        }
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    pdf_loaded = pdf_processor is not None and len(pdf_processor.get_chunks()) > 0
    return {
        "status": "healthy",
        "pdf_loaded": pdf_loaded,
        "chunks_count": len(pdf_processor.get_chunks()) if pdf_loaded else 0
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload PDF file and process it
    """
    global pdf_processor, qa_chain
    
    # Check if file is PDF
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    try:
        # Save uploaded file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Initialize PDF processor
        pdf_processor = PDFProcessor(chunk_size=1000, chunk_overlap=200)
        
        # Process PDF
        full_text, chunks = pdf_processor.process_pdf(str(file_path))
        
        # Initialize QA chain
        qa_chain = QAChain(model_name="llama-3.1-8b-instant", temperature=0.7)
        
        return {
            "message": "PDF uploaded and processed successfully",
            "filename": file.filename,
            "text_length": len(full_text),
            "chunks_count": len(chunks),
            "status": "ready"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.post("/ask", response_model=AnswerResponse)
async def ask_question(question_data: Question):
    """
    Ask a question about the loaded PDF
    """
    global pdf_processor, qa_chain
    
    # Check if PDF is loaded
    if pdf_processor is None or qa_chain is None:
        raise HTTPException(status_code=400, detail="Please upload a PDF first")
    
    if not pdf_processor.get_chunks():
        raise HTTPException(status_code=400, detail="No PDF content available")
    
    try:
        # Find relevant chunks
        relevant_chunks = pdf_processor.find_relevant_chunks(
            question_data.question, 
            top_k=question_data.top_k
        )
        
        if not relevant_chunks:
            return AnswerResponse(
                question=question_data.question,
                answer="No relevant content found in the document.",
                chunks_used=0
            )
        
        # Generate answer
        answer = qa_chain.answer_with_chunks(question_data.question, relevant_chunks)
        
        return AnswerResponse(
            question=question_data.question,
            answer=answer,
            chunks_used=len(relevant_chunks)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating answer: {str(e)}")


@app.get("/chunks")
async def get_chunks():
    """Get all text chunks from the loaded PDF"""
    global pdf_processor
    
    if pdf_processor is None:
        raise HTTPException(status_code=400, detail="Please upload a PDF first")
    
    chunks = pdf_processor.get_chunks()
    
    return {
        "chunks_count": len(chunks),
        "chunks": chunks[:5]  # Return first 5 chunks as preview
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
