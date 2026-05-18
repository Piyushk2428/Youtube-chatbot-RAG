# YouTube RAG Chatbot - Complete Setup & Usage Guide

## 📋 What You've Received

A complete Streamlit web application for building and querying a RAG (Retrieval-Augmented Generation) system from YouTube video transcripts.

### Files Included:

1. **app.py** - Main Streamlit web application
2. **rag.py** - RAG engine with embeddings and retrieval logic
3. **transcript.py** - YouTube transcript extraction utilities
4. **requirements.txt** - Python package dependencies
5. **.env.example** - Template for environment variables
6. **README.md** - Detailed documentation
7. **quickstart.sh** - Quick start script (Linux/Mac)
8. **quickstart.bat** - Quick start script (Windows)
9. **SETUP.md** - This file

## 🚀 Quick Start (2 Minutes)

### Option 1: Automatic (Windows)
```bash
quickstart.bat
```

### Option 2: Automatic (Linux/Mac)
```bash
chmod +x quickstart.sh
./quickstart.sh
```

### Option 3: Manual

```bash
# 1. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env file and add your API key
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=sk-...

# 4. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🔑 Getting Your OpenAI API Key

1. Visit https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (you won't see it again!)
5. Paste in `.env` file or Streamlit sidebar

**Note:** OpenAI charges for API usage. Check pricing at https://openai.com/pricing

## 💻 System Requirements

- **Python:** 3.8 or higher
- **RAM:** 4GB minimum (8GB recommended)
- **Storage:** ~1GB for dependencies
- **Internet:** Required for OpenAI API and YouTube access

## 🎯 How to Use the App

### Step 1: Load a Video
1. Go to "📝 Upload Video" tab
2. Paste a YouTube URL (supports these formats):
   - `https://www.youtube.com/watch?v=VIDEO_ID`
   - `https://youtu.be/VIDEO_ID`
3. Click "📥 Load & Process Video"
4. Wait for transcript extraction (usually 10-30 seconds)

### Step 2: Ask Questions
1. Go to "💬 Chat" tab
2. Type your question in the text input
3. Get instant responses with source citations
4. Click "📚 View Source Chunks" to see where answers come from

### Step 3: Explore Results
- **Chat History:** Visible in the Chat tab
- **Transcript Stats:** View transcript length and chunk count
- **Source Chunks:** See exact transcript excerpts used for answers

## ⚙️ Configuration Options

In the sidebar, you can customize:

| Setting | Options | Impact |
|---------|---------|--------|
| **LLM Model** | gpt-3.5-turbo, gpt-4 | Speed vs Quality (GPT-4 better but slower/expensive) |
| **Chunk Size** | 200-1000 chars | Larger = more context, less precise retrieval |
| **Chunk Overlap** | 0-200 chars | More overlap = better continuity, slower processing |
| **API Key** | Any valid OpenAI key | Required for every query |

## 🎓 Understanding RAG

**RAG = Retrieval-Augmented Generation**

```
1. User uploads video
   ↓
2. System extracts transcript
   ↓
3. Text split into overlapping chunks (500 chars)
   ↓
4. Each chunk converted to vector embedding (OpenAI)
   ↓
5. Vectors stored in FAISS (fast similarity search)
   ↓
6. User asks question
   ↓
7. Question embedded and compared to all chunks
   ↓
8. Top 3 most similar chunks retrieved
   ↓
9. Chunks + question sent to LLM (GPT-3.5 or GPT-4)
   ↓
10. LLM generates response using retrieved context
    ↓
11. Response displayed with source chunks
```

## 💡 Tips for Best Results

### Questions to Ask
✅ **Good questions:**
- "What are the main topics?"
- "Summarize the video"
- "What was said about [topic]?"
- "Who was mentioned?"
- "What statistics were shared?"

❌ **Avoid:**
- Questions requiring content not in video
- Questions about multiple videos at once
- Very long multi-part questions

### Optimizing Performance

1. **For accuracy:** Use GPT-4 (slower but better understanding)
2. **For speed:** Use GPT-3.5-turbo (fast, usually good enough)
3. **For long videos:** Increase chunk size to 700-800
4. **For short videos:** Decrease chunk size to 300-400

### Cost Optimization

```
Estimated costs per query:
- Transcription extraction: Free (youtube-transcript-api)
- Embeddings: ~$0.0001 (very cheap)
- LLM response: 
  * GPT-3.5-turbo: ~$0.001-0.005 per query
  * GPT-4: ~$0.01-0.05 per query
```

## 🐛 Troubleshooting

### "Failed to extract transcript"
- Video doesn't have captions? → Add captions or try another video
- Age-restricted video? → Some videos can't be accessed
- Try URL formats:
  - `https://www.youtube.com/watch?v=xxxxxxxxxx`
  - `https://youtu.be/xxxxxxxxxx`

### "Error: Invalid API key"
- Key expired or revoked? → Get new key from OpenAI
- Used in wrong .env location? → Make sure .env in project root
- Check API key has credits → Go to platform.openai.com/account/usage

### "Vector store not initialized"
- Did you load a video first? → Use "Upload Video" tab
- Did transcript extraction succeed? → Check for error messages
- Try refreshing: Press Ctrl+R or clear cache

### "Slow responses"
- Using GPT-4? → Switch to GPT-3.5-turbo for testing
- Large transcript? → Increase chunk size
- Poor internet? → Check connection

### "Module not found" errors
- Dependencies not installed? → Run `pip install -r requirements.txt`
- Wrong virtual environment? → Verify venv is activated
- Missing .env file? → Create from .env.example

## 📊 Example Workflows

### Workflow 1: Research
```
1. Load TED Talk about AI ethics
2. Ask: "What are the main ethical concerns?"
3. Ask: "Who are the key figures mentioned?"
4. Export chat for report
```

### Workflow 2: Learning
```
1. Load tutorial video
2. Ask: "Summarize the key concepts"
3. Ask: "What tools were used?"
4. Ask: "What are the limitations?"
```

### Workflow 3: Content Analysis
```
1. Load product launch video
2. Ask: "What are the new features?"
3. Ask: "What's the pricing?"
4. Ask: "Who is the target audience?"
```

## 🔐 Security & Privacy

- ✅ Your API key is only sent to OpenAI
- ✅ Transcripts are stored locally in memory
- ✅ No data is stored on external servers
- ⚠️ Keep your .env file secret (add to .gitignore)
- ⚠️ Don't commit .env to git/GitHub

## 📈 Scaling & Advanced Usage

### For Production Use:

1. **API Key Management:**
   ```python
   # Use Streamlit secrets instead of .env
   import streamlit as st
   api_key = st.secrets["openai_api_key"]
   ```

2. **Persistent Storage:**
   ```python
   # Save FAISS indices to disk
   vector_store.save_local("faiss_index")
   ```

3. **Multi-Video Support:**
   - Modify app.py to support multiple loaded videos
   - Each video gets separate FAISS index
   - Switch between videos in sidebar

4. **Database Integration:**
   - Save conversation history to database
   - Track user queries and responses
   - Build analytics dashboard

## 🤝 Contributing & Customization

### Customize LLM Model
Edit `rag.py`:
```python
# Change default model
self.llm = ChatOpenAI(model_name="gpt-4", temperature=0.5)

# Adjust creativity (0=deterministic, 1=creative)
temperature=0.3  # Lower = more focused
```

### Customize Chunking Strategy
Edit `rag.py`:
```python
# Different splitting strategies
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100,
    separators=["\n\n", "\n", ".", " ", ""]
)
```

### Add New Features
Ideas:
- ✨ Multi-language support
- 📹 Multiple video support
- 💾 Save/load conversations
- 🌐 Web search integration
- 📊 Analytics dashboard

## 📚 Resources

- **Streamlit Docs:** https://docs.streamlit.io
- **LangChain Docs:** https://python.langchain.com
- **OpenAI Docs:** https://platform.openai.com/docs
- **FAISS Guide:** https://github.com/facebookresearch/faiss
- **YouTube Transcript API:** https://github.com/jdepoix/youtube-transcript-api

## ❓ FAQs

**Q: How much will this cost?**
A: Depends on usage. Test with GPT-3.5-turbo (~$0.001-0.005/query) first.

**Q: Can I use other LLM providers?**
A: Yes! Modify rag.py to support Anthropic, HuggingFace, Llama, etc.

**Q: What if video has no captions?**
A: YouTube provides auto-generated captions for most videos, but if not available, you'll need manual captions.

**Q: Can I save conversations?**
A: Yes! Add export functionality to app.py to save as JSON/CSV/TXT.

**Q: Is my data private?**
A: Transcripts are processed locally. Only embeddings and queries sent to OpenAI.

**Q: How many videos can I load?**
A: Currently one per session. Reload to switch videos.

## 🎉 You're Ready!

1. Copy all files to your project directory
2. Run `quickstart.bat` (Windows) or `quickstart.sh` (Mac/Linux)
3. Add your OpenAI API key
4. Start asking questions!

## 📞 Support

For issues:
1. Check the Troubleshooting section above
2. Review error messages carefully
3. Try with a different YouTube video
4. Check OpenAI API status: https://status.openai.com

---

**Happy questioning! 🚀**
