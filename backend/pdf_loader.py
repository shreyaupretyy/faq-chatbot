"""
PDF Loader Module
Handles PDF loading and text splitting using LangChain
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List


class PDFProcessor:
    """Class to handle PDF loading and text processing"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize the PDF processor
        
        Args:
            chunk_size: Size of each text chunk
            chunk_overlap: Overlap between chunks for context preservation
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )
        self.chunks = []
        self.full_text = ""
    
    def load_pdf(self, pdf_path: str) -> str:
        """
        Load PDF and extract text
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Full text content of the PDF
        """
        try:
            loader = PyPDFLoader(pdf_path)
            pages = loader.load()
            
            # Combine all pages into full text
            self.full_text = "\n\n".join([page.page_content for page in pages])
            
            return self.full_text
        except Exception as e:
            raise Exception(f"Error loading PDF: {str(e)}")
    
    def split_text(self, text: str = None) -> List[str]:
        """
        Split text into chunks
        
        Args:
            text: Text to split (if None, uses loaded PDF text)
            
        Returns:
            List of text chunks
        """
        if text is None:
            text = self.full_text
        
        if not text:
            raise ValueError("No text to split. Load a PDF first.")
        
        # Split text into chunks
        self.chunks = self.text_splitter.split_text(text)
        
        return self.chunks
    
    def process_pdf(self, pdf_path: str) -> tuple:
        """
        Complete PDF processing pipeline
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Tuple of (full_text, chunks)
        """
        full_text = self.load_pdf(pdf_path)
        chunks = self.split_text()
        
        return full_text, chunks
    
    def find_relevant_chunks(self, query: str, top_k: int = 3) -> List[str]:
        """
        Simple keyword-based search to find relevant chunks
        
        Args:
            query: User's question
            top_k: Number of top chunks to return
            
        Returns:
            List of most relevant chunks
        """
        if not self.chunks:
            return []
        
        # Simple keyword matching (count matching words)
        query_words = set(query.lower().split())
        
        chunk_scores = []
        for i, chunk in enumerate(self.chunks):
            chunk_words = set(chunk.lower().split())
            # Calculate overlap score
            overlap = len(query_words.intersection(chunk_words))
            chunk_scores.append((i, overlap, chunk))
        
        # Sort by score and return top_k
        chunk_scores.sort(key=lambda x: x[1], reverse=True)
        
        # Return top chunks
        relevant_chunks = [chunk for _, _, chunk in chunk_scores[:top_k]]
        
        return relevant_chunks
    
    def get_chunks(self) -> List[str]:
        """Return all chunks"""
        return self.chunks
    
    def get_full_text(self) -> str:
        """Return full text"""
        return self.full_text
