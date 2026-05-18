"""
RAG (Retrieval-Augmented Generation) engine for YouTube video chatbot.
Handles text chunking, embeddings, retrieval, and LLM responses.
"""
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from typing import Optional, List, Tuple
import os


class YouTubeRAGEngine:
    """RAG engine for YouTube transcripts."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        """
        Initialize RAG engine.
        
        Args:
            api_key: OpenAI API key (if None, uses OPENAI_API_KEY env var)
            model: LLM model name
        """
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
        
        self.model_name = model
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = None
        self.llm = ChatOpenAI(model_name=model, temperature=0.7)
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        self.qa_chain = None
    
    def chunk_text(self, text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> List[str]:
        """
        Split text into chunks for embeddings.
        
        Args:
            text: Input text (e.g., transcript)
            chunk_size: Size of each chunk
            chunk_overlap: Overlap between chunks
        
        Returns:
            List of text chunks
        """
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        return splitter.split_text(text)
    
    def build_vector_store(self, transcript: str, chunk_size: int = 500, chunk_overlap: int = 50) -> bool:
        """
        Build FAISS vector store from transcript.
        
        Args:
            transcript: Full transcript text
            chunk_size: Size of each chunk
            chunk_overlap: Overlap between chunks
        
        Returns:
            True if successful
        """
        try:
            chunks = self.chunk_text(transcript, chunk_size, chunk_overlap)
            
            if not chunks:
                return False
            
            # Create FAISS vector store from chunks
            self.vector_store = FAISS.from_texts(
                chunks,
                self.embeddings,
                metadatas=[{"chunk_id": i} for i in range(len(chunks))]
            )
            
            # Create QA chain with retriever
            self.qa_chain = ConversationalRetrievalChain.from_llm(
                self.llm,
                retriever=self.vector_store.as_retriever(search_kwargs={"k": 3}),
                memory=self.memory,
                verbose=False
            )
            
            return True
        except Exception as e:
            print(f"Error building vector store: {e}")
            return False
    
    def query(self, question: str) -> str:
        """
        Ask a question about the transcript.
        
        Args:
            question: User question
        
        Returns:
            Response from LLM
        """
        if not self.qa_chain:
            return "Error: Vector store not initialized. Please upload a transcript first."
        
        try:
            response = self.qa_chain({"question": question})
            return response.get("answer", "No answer generated.")
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def get_relevant_chunks(self, question: str, k: int = 3) -> List[Tuple[str, float]]:
        """
        Get relevant text chunks for a question.
        
        Args:
            question: User question
            k: Number of chunks to retrieve
        
        Returns:
            List of (text, similarity_score) tuples
        """
        if not self.vector_store:
            return []
        
        try:
            results = self.vector_store.similarity_search_with_scores(question, k=k)
            return [(doc.page_content, score) for doc, score in results]
        except Exception as e:
            print(f"Error retrieving chunks: {e}")
            return []
    
    def clear_memory(self):
        """Clear conversation memory."""
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        if self.qa_chain:
            self.qa_chain.memory = self.memory
