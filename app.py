"""
Streamlit web app for YouTube video RAG chatbot.
"""
import streamlit as st
import os
from dotenv import load_dotenv
from transcript import get_transcript, extract_video_id
from rag import YouTubeRAGEngine

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="YouTube RAG Chatbot",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main { padding: 2rem; }
    .stTabs [data-baseweb="tab-list"] button { font-size: 1.1em; }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "rag_engine" not in st.session_state:
    st.session_state.rag_engine = None

if "transcript" not in st.session_state:
    st.session_state.transcript = None

if "video_url" not in st.session_state:
    st.session_state.video_url = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Header
st.title("🎥 YouTube RAG Chatbot")
st.markdown("Ask questions about YouTube videos using AI-powered retrieval-augmented generation")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key input
    api_key = st.text_input(
        "OpenAI API Key",
        value=os.getenv("OPENAI_API_KEY", ""),
        type="password",
        help="Get your key from https://platform.openai.com/api-keys"
    )
    
    # Model selection
    model = st.selectbox(
        "LLM Model",
        ["gpt-3.5-turbo", "gpt-4"],
        help="Choose the language model"
    )
    
    # Chunk settings
    st.subheader("Chunking Settings")
    chunk_size = st.slider("Chunk Size", 200, 1000, 500, step=100)
    chunk_overlap = st.slider("Chunk Overlap", 0, 200, 50, step=10)
    
    st.divider()
    
    # Clear history button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        if st.session_state.rag_engine:
            st.session_state.rag_engine.clear_memory()
        st.success("Chat history cleared!")

# Main content tabs
tab1, tab2 = st.tabs(["📝 Upload Video", "💬 Chat"])

with tab1:
    st.subheader("Step 1: Enter YouTube Video URL")
    
    video_url = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        help="Paste a YouTube video link or short URL"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📥 Load & Process Video", use_container_width=True):
            if not api_key:
                st.error("❌ Please enter your OpenAI API key in the sidebar")
            elif not video_url:
                st.error("❌ Please enter a YouTube URL")
            else:
                with st.spinner("Extracting transcript..."):
                    # Extract transcript
                    transcript = get_transcript(video_url)
                    
                    if not transcript:
                        st.error("❌ Failed to extract transcript. Make sure the video has captions enabled.")
                    else:
                        st.success(f"✅ Transcript extracted! ({len(transcript)} characters)")
                        st.session_state.transcript = transcript
                        st.session_state.video_url = video_url
                        
                        # Initialize RAG engine
                        with st.spinner("Building RAG model..."):
                            engine = YouTubeRAGEngine(api_key=api_key, model=model)
                            success = engine.build_vector_store(
                                transcript,
                                chunk_size=chunk_size,
                                chunk_overlap=chunk_overlap
                            )
                            
                            if success:
                                st.session_state.rag_engine = engine
                                st.success("✅ RAG model ready! You can now ask questions in the Chat tab.")
                                st.session_state.chat_history = []
                            else:
                                st.error("❌ Failed to build RAG model")
    
    with col2:
        if st.button("📊 Show Transcript Stats", use_container_width=True):
            if st.session_state.transcript:
                transcript_text = st.session_state.transcript
                st.info(f"""
                **Transcript Statistics:**
                - Characters: {len(transcript_text):,}
                - Words: {len(transcript_text.split()):,}
                - Estimated chunks: {len(transcript_text) // chunk_size}
                """)
            else:
                st.warning("No transcript loaded yet")
    
    # Show transcript preview
    if st.session_state.transcript:
        with st.expander("👀 View Transcript Preview"):
            preview_length = st.slider("Preview length (characters)", 100, 2000, 500)
            st.text_area(
                "Transcript Preview",
                st.session_state.transcript[:preview_length] + "...",
                height=200,
                disabled=True
            )

with tab2:
    st.subheader("💬 Ask Questions About the Video")
    
    if not st.session_state.rag_engine:
        st.warning("⚠️ No video loaded yet. Please upload a video in the 'Upload Video' tab first.")
    else:
        st.success(f"✅ Video loaded: {st.session_state.video_url}")
        
        # Chat interface
        st.markdown("---")
        
        # Display chat history
        for i, (role, message) in enumerate(st.session_state.chat_history):
            with st.chat_message(role):
                st.write(message)
        
        # User input
        user_question = st.chat_input("Ask a question about the video...", key="chat_input")
        
        if user_question:
            # Add user message to history
            st.session_state.chat_history.append(("user", user_question))
            
            with st.chat_message("user"):
                st.write(user_question)
            
            # Generate response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = st.session_state.rag_engine.query(user_question)
                    st.write(response)
                    
                    # Show relevant chunks
                    with st.expander("📚 View Source Chunks"):
                        chunks = st.session_state.rag_engine.get_relevant_chunks(
                            user_question, 
                            k=3
                        )
                        for i, (chunk, score) in enumerate(chunks, 1):
                            st.caption(f"Chunk {i} (relevance: {1-score:.2f})")
                            st.text(chunk[:300] + "..." if len(chunk) > 300 else chunk)
            
            # Add assistant response to history
            st.session_state.chat_history.append(("assistant", response))
            
            # Rerun to update chat display
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
**Tips:**
- 🎯 Ask specific questions about the video content
- 📌 The bot retrieves the most relevant parts of the transcript
- 💾 Your chat history is saved during the session
- 🔄 Reload a video to start a fresh conversation
""")
