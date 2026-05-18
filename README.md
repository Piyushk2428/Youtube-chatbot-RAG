# YouTube RAG Chatbot 🎥

An intelligent Streamlit web app that lets you chat with YouTube video transcripts using Retrieval-Augmented Generation (RAG).

## Features

✨ **Key Capabilities:**
- Extract transcripts from any YouTube video with captions
- Build a RAG (Retrieval-Augmented Generation) system automatically
- Ask natural language questions about video content
- View source chunks to see how answers are generated
- Support for multiple LLM models (GPT-3.5-turbo, GPT-4)
- Customizable text chunking and retrieval settings
- Session-based conversation history

## Architecture

```
YouTube URL 
    ↓
Extract Transcript (youtube-transcript-api)
    ↓
Chunk Text (LangChain RecursiveCharacterTextSplitter)
    ↓
Generate Embeddings (OpenAI)
    ↓
Store in FAISS Vector DB
    ↓
User Query
    ↓
Retrieve Similar Chunks + LLM Context → Response
```

## Prerequisites

- Python 3.8+
- OpenAI API key (get one from https://platform.openai.com/api-keys)

## Installation

1. **Clone or download the project files**

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
# Create a .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

## Usage

**Start the Streamlit app:**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### How to Use:

1. **Configure Settings** (Sidebar):
   - Enter your OpenAI API Key
   - Select preferred LLM model
   - Adjust chunk size and overlap if needed

2. **Upload Video** (Upload Video Tab):
   - Paste a YouTube URL
   - Click "Load & Process Video"
   - Wait for transcript extraction and RAG model building
   - View transcript statistics

3. **Chat** (Chat Tab):
   - Ask questions about the video
   - View relevant source chunks
   - Chat history is maintained during the session
   - Clear history anytime from the sidebar

## Project Structure

```
.
├── app.py                 # Main Streamlit app
├── rag.py                # RAG engine (embeddings, retrieval, LLM)
├── transcript.py         # YouTube transcript extraction
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variable template
└── README.md            # This file
```

## Configuration

### Sidebar Settings

- **OpenAI API Key**: Required for embeddings and LLM responses
- **LLM Model**: Choose between gpt-3.5-turbo (faster, cheaper) or gpt-4 (more capable)
- **Chunk Size**: Size of text chunks for embeddings (200-1000 chars)
- **Chunk Overlap**: Overlap between chunks to maintain context (0-200 chars)

### Environment Variables

Create a `.env` file:
```
OPENAI_API_KEY=sk-...
```

Or set via Streamlit secrets for cloud deployment.

## Examples

**Good questions to ask:**

- "What are the main topics covered?"
- "Summarize the key points"
- "What was mentioned about [specific topic]?"
- "Explain [concept] from the video"
- "When was [event/thing] mentioned?"

## Troubleshooting

### "Failed to extract transcript"
- Make sure the video has captions enabled
- Try with a different video
- Check your internet connection

### "Error: Invalid API key"
- Verify your OpenAI API key is correct
- Ensure the key has sufficient credits
- Check the key hasn't been revoked

### "Vector store not initialized"
- Make sure you've successfully loaded a video first
- Try reloading the video

### Slow responses
- GPT-4 is slower but more accurate
- Try reducing chunk size to retrieve fewer but more relevant chunks
- Check your internet connection

## Advanced Usage

### Customizing the RAG Pipeline

Edit `rag.py` to modify:
- **Chunk size**: Adjust `chunk_size` parameter (larger = more context, slower)
- **Similarity search**: Change `k` parameter in `get_relevant_chunks()` to retrieve more/fewer chunks
- **Temperature**: Adjust LLM creativity (0 = deterministic, 1 = creative)

### Saving Conversations

Modify `app.py` to add conversation export functionality:
```python
# Add a download button to export chat history as JSON
```

## Limitations

- Requires YouTube captions to be available
- Limited by OpenAI API rate limits and costs
- FAISS index is temporary (not persisted between sessions)
- Single video per session (reload to switch videos)
- Context window limited by LLM model (4K for GPT-3.5-turbo, 8K for GPT-4)

## Performance Tips

1. **Optimal chunk size**: 400-600 characters for most transcripts
2. **Retrieval count**: 3-5 chunks usually sufficient for context
3. **Model choice**: Use gpt-3.5-turbo for faster responses, gpt-4 for quality
4. **Long videos**: May take longer to process initially

## Future Enhancements

Possible additions:
- [ ] Multi-video support
- [ ] Persistent vector store (save/load indices)
- [ ] Support for other LLM providers (Anthropic, HuggingFace)
- [ ] Multi-language transcript support
- [ ] Conversation export (JSON, PDF)
- [ ] Web search integration
- [ ] Audio file support (transcription)

## License

MIT

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the LangChain documentation
3. Check OpenAI API documentation

## Credits

Built with:
- [Streamlit](https://streamlit.io/) - Web framework
- [LangChain](https://python.langchain.com/) - LLM framework
- [OpenAI](https://openai.com/) - LLM and embeddings
- [FAISS](https://github.com/facebookresearch/faiss) - Vector search
- [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) - Transcript extraction
