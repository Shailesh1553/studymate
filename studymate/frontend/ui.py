import streamlit as st
import time

def init_session_state():
    """Initialize session state variables"""
    if 'processed' not in st.session_state:
        st.session_state.processed = False
    if 'index' not in st.session_state:
        st.session_state.index = None
    if 'embeddings' not in st.session_state:
        st.session_state.embeddings = None
    if 'chunks' not in st.session_state:
        st.session_state.chunks = None
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'pdf_name' not in st.session_state:
        st.session_state.pdf_name = None

def render_sidebar():
    """Render the sidebar with information and controls"""
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/3448/3448635.png", width=80)
        st.title("StudyMate")
        st.markdown("---")
        
        st.markdown("### How to Use")
        st.markdown("""
        1. Upload a PDF document (textbook, notes, paper)
        2. Wait for processing to complete
        3. Ask questions about the content
        4. View conversation history
        """)
        
        st.markdown("### Supported Content")
        st.markdown("""
        - Textbooks
        - Lecture notes
        - Research papers
        - Study guides
        - Any educational PDFs
        """)
        
        st.markdown("### Technologies")
        st.markdown("""
        - **PyMuPDF**: PDF text extraction
        - **SentenceTransformers**: Text embeddings
        - **FAISS**: Semantic search
        - **Mistral**: Answer generation
        """)
        
        st.markdown("---")
        
        if st.session_state.processed and st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

def render_chat_message(role, content):
    """Render a chat message with appropriate styling"""
    if role == "user":
        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(content)
    else:
        with st.chat_message("assistant", avatar="📚"):
            st.markdown(content)

def render_chat_interface(ask_question_callback):
    """Render the main chat interface"""
    # Display chat messages
    for message in st.session_state.messages:
        render_chat_message(message["role"], message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask a question about your document..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        render_chat_message("user", prompt)
        
        # Generate assistant response
        with st.chat_message("assistant", avatar="📚"):
            message_placeholder = st.empty()
            full_response = ""
            
            # Get answer from backend
            answer, retrieved, indices = ask_question_callback(
                prompt, 
                st.session_state.index, 
                st.session_state.chunks, 
                st.session_state.embeddings
            )
            
            # Simulate streaming response
            for chunk in answer.split():
                full_response += chunk + " "
                time.sleep(0.05)
                message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)
            
            # Add expandable section for sources
            with st.expander("View source references"):
                for i, chunk in enumerate(retrieved):
                    st.markdown(f"**Source {i+1}:**")
                    st.info(chunk[:500] + "..." if len(chunk) > 500 else chunk)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": answer})

def render_file_upload(process_pdf_callback):
    """Render the file upload section"""
    st.header("Upload Study Materials")
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file", 
        type="pdf", 
        help="Upload your textbook, lecture notes, or research paper"
    )
    
    if uploaded_file is not None:
        if not st.session_state.processed or st.session_state.pdf_name != uploaded_file.name:
            with st.spinner("Processing PDF... This may take a moment."):
                try:
                    st.session_state.index, st.session_state.embeddings, st.session_state.chunks = process_pdf_callback(uploaded_file)
                    st.session_state.processed = True
                    st.session_state.pdf_name = uploaded_file.name
                    st.session_state.messages = []
                    st.success("✅ PDF processed successfully! You can now ask questions.")
                except Exception as e:
                    st.error(f"Error processing PDF: {str(e)}")
        
        st.markdown(f"**Current document:** {uploaded_file.name}")
        
        return True
    return False

def render_ui(process_pdf_callback, ask_question_callback):
    """Main UI rendering function"""
    # Page configuration
    st.set_page_config(
        page_title="StudyMate - AI-Powered PDF Q&A",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    init_session_state()
    
    # Apply custom CSS
    try:
        with open("assets/style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        # Use default styling if CSS file is not found
        pass
    
    # Render sidebar
    render_sidebar()
    
    # Main content area
    st.title("📚 StudyMate: AI-Powered PDF Q&A")
    st.markdown("Upload your study materials and ask questions in natural language.")
    
    # File upload section
    file_processed = render_file_upload(process_pdf_callback)
    
    # Chat interface (only show if PDF is processed)
    if st.session_state.processed:
        st.markdown("---")
        st.header("Chat with Your Documents")
        render_chat_interface(ask_question_callback)
    elif file_processed:
        st.info("Please upload a PDF file to get started.")