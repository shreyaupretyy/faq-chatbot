"""
Streamlit Frontend for FAQ Chatbot
Simple UI for PDF upload and question answering
"""

import streamlit as st
import requests
import os
from pathlib import Path

# Configuration
BACKEND_URL = "http://localhost:8000"

# Page config
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1F77B4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #E3F2FD;
        border-left: 4px solid #1976D2;
    }
    .assistant-message {
        background-color: #F5F5F5;
        border-left: 4px solid #4CAF50;
    }
    </style>
""", unsafe_allow_html=True)


def check_backend_health():
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def upload_pdf(file):
    """Upload PDF to backend"""
    try:
        files = {"file": (file.name, file, "application/pdf")}
        response = requests.post(f"{BACKEND_URL}/upload", files=files)
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json()
    except Exception as e:
        return False, {"error": str(e)}


def ask_question(question, top_k=3):
    """Ask a question to the backend"""
    try:
        payload = {"question": question, "top_k": top_k}
        response = requests.post(f"{BACKEND_URL}/ask", json=payload)
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json()
    except Exception as e:
        return False, {"error": str(e)}


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False

if "pdf_info" not in st.session_state:
    st.session_state.pdf_info = None


# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">📄 FAQ Chatbot</h1>', unsafe_allow_html=True)
    st.markdown("### Ask questions about your PDF documents")
    
    # Check backend health
    if not check_backend_health():
        st.error("⚠️ Backend server is not running. Please start the backend server first.")
        st.info("Run: `cd backend && python main.py`")
        return
    
    # Sidebar for PDF upload
    with st.sidebar:
        st.header("📤 Upload PDF")
        
        uploaded_file = st.file_uploader(
            "Choose a PDF file",
            type=["pdf"],
            help="Upload a PDF document to ask questions about"
        )
        
        if uploaded_file is not None:
            if st.button("Process PDF", type="primary"):
                with st.spinner("Processing PDF..."):
                    success, result = upload_pdf(uploaded_file)
                    
                    if success:
                        st.session_state.pdf_uploaded = True
                        st.session_state.pdf_info = result
                        st.session_state.messages = []  # Clear chat history
                        st.success(f"✅ {result['message']}")
                        st.info(f"📊 Chunks created: {result['chunks_count']}")
                        st.rerun()
                    else:
                        st.error(f"❌ Error: {result.get('detail', 'Unknown error')}")
        
        # Show PDF info if uploaded
        if st.session_state.pdf_uploaded and st.session_state.pdf_info:
            st.divider()
            st.subheader("📋 Document Info")
            info = st.session_state.pdf_info
            st.write(f"**Filename:** {info['filename']}")
            st.write(f"**Text Length:** {info['text_length']:,} chars")
            st.write(f"**Chunks:** {info['chunks_count']}")
            st.write(f"**Status:** {info['status']} ✅")
            
            if st.button("Clear Chat History"):
                st.session_state.messages = []
                st.rerun()
        
        st.divider()
        st.subheader("⚙️ Settings")
        top_k = st.slider(
            "Number of context chunks",
            min_value=1,
            max_value=5,
            value=3,
            help="Number of relevant text chunks to use for answering"
        )
        st.session_state.top_k = top_k
    
    # Main chat interface
    if not st.session_state.pdf_uploaded:
        st.info("👈 Please upload a PDF document from the sidebar to get started.")
        
        # Show example questions
        st.markdown("### 💡 Example Questions You Can Ask:")
        st.markdown("""
        - What is the main topic of this document?
        - Can you summarize the key points?
        - What does the document say about [specific topic]?
        - Are there any conclusions mentioned?
        """)
    else:
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if "chunks_used" in message:
                    st.caption(f"📚 Used {message['chunks_used']} context chunks")
        
        # Chat input
        if question := st.chat_input("Ask a question about the PDF..."):
            # Add user message to chat
            st.session_state.messages.append({"role": "user", "content": question})
            
            with st.chat_message("user"):
                st.markdown(question)
            
            # Get answer from backend
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    success, result = ask_question(
                        question, 
                        st.session_state.get("top_k", 3)
                    )
                    
                    if success:
                        answer = result["answer"]
                        chunks_used = result["chunks_used"]
                        
                        st.markdown(answer)
                        st.caption(f"📚 Used {chunks_used} context chunks")
                        
                        # Add assistant message to chat
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "chunks_used": chunks_used
                        })
                    else:
                        error_msg = f"❌ Error: {result.get('detail', 'Unknown error')}"
                        st.error(error_msg)
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": error_msg
                        })


if __name__ == "__main__":
    main()
