"""
Question Answering Chain Module
Handles LLM integration and prompt engineering
"""

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from typing import List
import os


class QAChain:
    """Question Answering Chain using LangChain"""
    
    def __init__(self, model_name: str = "llama-3.1-8b-instant", temperature: float = 0.7):
        """
        Initialize the QA Chain
        
        Args:
            model_name: Groq model name (llama-3.1-8b-instant, llama-3.3-70b-versatile, mixtral-8x7b-32768)
            temperature: Temperature for response generation
        """
        self.model_name = model_name
        self.temperature = temperature
        
        # Initialize the LLM
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.llm = ChatGroq(
            model_name=model_name,
            temperature=temperature,
            groq_api_key=api_key
        )
        
        # Create prompt template
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a helpful assistant that answers questions based on the provided context from a PDF document.

Context:
{context}

Question: {question}

Please provide a clear and concise answer based on the context above. If the answer cannot be found in the context, say "I cannot find the answer in the provided document."

Answer:"""
        )
    
    def answer_question(self, question: str, context: str) -> str:
        """
        Answer a question based on context
        
        Args:
            question: User's question
            context: Relevant context from PDF
            
        Returns:
            Generated answer
        """
        try:
            prompt = self.prompt_template.format(context=context, question=question)
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            raise Exception(f"Error generating answer: {str(e)}")
    
    def answer_with_chunks(self, question: str, chunks: List[str]) -> str:
        """
        Answer a question using multiple chunks as context
        
        Args:
            question: User's question
            chunks: List of relevant text chunks
            
        Returns:
            Generated answer
        """
        # Combine chunks into single context
        context = "\n\n---\n\n".join(chunks)
        
        return self.answer_question(question, context)


class SimpleLLMQuery:
    """Simple LLM query without LangChain chains (alternative approach)"""
    
    def __init__(self, model_name: str = "llama-3.1-8b-instant", temperature: float = 0.7):
        """Initialize Simple LLM Query"""
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.llm = ChatGroq(
            model_name=model_name,
            temperature=temperature,
            groq_api_key=api_key
        )
    
    def query(self, question: str, context: str) -> str:
        """
        Direct query to LLM
        
        Args:
            question: User's question
            context: Context from PDF
            
        Returns:
            LLM response
        """
        prompt = f"""You are a helpful assistant that answers questions based on the provided context from a PDF document.

Context:
{context}

Question: {question}

Please provide a clear and concise answer based on the context above. If the answer cannot be found in the context, say "I cannot find the answer in the provided document."

Answer:"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            raise Exception(f"Error generating answer: {str(e)}")
