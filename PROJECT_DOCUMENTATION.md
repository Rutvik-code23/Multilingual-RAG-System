# 📊 Multilingual RAG Chatbot - Complete Technical Documentation

## 🎯 Project Overview

A production-ready, AI-powered document assistant that enables users to interact with PDF documents through natural language queries in **English**, **Hindi**, and **Gujarati**. The system leverages Retrieval-Augmented Generation (RAG) architecture to provide accurate, context-aware answers extracted directly from uploaded documents.

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND LAYER                           │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  HTML/CSS/JS (TailwindCSS + Marked.js + FontAwesome)│   │
│  │  - Web Interface                                    │   │
│  │  - Voice Input Recording                            │   │
│  │  - Real-time Streaming Display                      │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST API
┌────────────────────────▼────────────────────────────────────┐
│                  BACKEND LAYER (Flask)                      │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  app.py - Main Application                          │   │
│  │  - Route Management                                 │   │
│  │  - Session Management (Flask-Session)               │   │
│  │  - Threading & Task Orchestration                   │   │
│  │  - Metadata Caching System                          │   │
│  └─────────────────────────────────────────────────────┘   │
└──────┬──────────┬──────────┬───────────┬───────────────────┘
       │          │          │           │
       ▼          ▼          ▼           ▼
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐
│ PDF OCR  │ │ Embedding│ │ LLM API  │ │ Speech-to-   │
│ Engine   │ │ & RAG    │ │ (Ollama) │ │ Text Engine  │
└──────────┘ └──────────┘ └──────────┘ └──────────────┘
```

---

## 🛠️ Complete Tech Stack

### **Backend Framework**
- **Flask 3.1.2**: Python web framework for routing, request handling, and API endpoints
- **Flask-Session 0.8.0**: Server-side session management with filesystem storage
- **Werkzeug 3.1.3**: WSGI utility library for Flask

### **Large Language Model (LLM)**
- **Gemma 3 (4B Parameters)**: Google's open-weight language model
- **Ollama**: Local LLM inference server running at `http://localhost:11434`
- **API Endpoint**: `/api/generate` for streaming text generation
- **Model Configuration**:
  - Temperature: 0.3 (low creativity for factual accuracy)
  - Max tokens: 800
  - Top-k: 40
  - Top-p: 0.9 (nucleus sampling)
  - Repeat penalty: 1.1

### **Embedding & Vector Search**
- **LaBSE (Language-agnostic BERT Sentence Embeddings)**: 
  - 768-dimensional embeddings
  - Supports 109 languages including English, Hindi, Gujarati
  - Max sequence length: 512 tokens
  - Loaded locally from `Models/LaBSE` directory
  
- **FAISS 1.12.0** (Facebook AI Similarity Search):
  - Index type: `IndexIDMap(IndexFlatIP)` - Inner Product with ID mapping
  - Stores normalized embeddings for cosine similarity search
  - Batch processing: 32 chunks per batch
  
- **TF-IDF Vectorizer** (scikit-learn):
  - Max features: 10,000
  - N-gram range: (1, 3) character-level n-grams
  - Analyzer: `char_wb` (character n-grams within word boundaries)
  - Sublinear TF scaling enabled
  - L2 normalization

### **PDF Processing & OCR**
- **PyMuPDF 1.26.4** (fitz):
  - PDF rendering and native text extraction
  - High-quality pixmap generation at 300 DPI
  - Page structure analysis (text blocks, image detection)
  
- **Tesseract OCR** (via pytesseract 0.3.13):
  - Multi-language support: Gujarati (guj) + Hindi (hin) + English (eng)
  - OCR Engine Mode: 3 (Default + LSTM neural network)
  - Page Segmentation Mode: 6 (Uniform block of text)
  - Image preprocessing pipeline:
    1. Grayscale conversion
    2. Contrast enhancement (2.0x)
    3. Sharpness enhancement (1.5x)
    4. Median filter noise removal (3x3 kernel)
    5. Adaptive thresholding (mean-based binarization)

### **Speech-to-Text**
- **Whisper Large V3 Turbo** (English):
  - OpenAI's multilingual speech recognition model
  - Processor: `WhisperProcessor`
  - Model: `WhisperForConditionalGeneration`
  
- **IndicWav2Vec Gujarati** (Gujarati):
  - Facebook's wav2vec 2.0 fine-tuned for Gujarati
  - Processor: `Wav2Vec2Processor`
  - Model: `Wav2Vec2ForCTC` (Connectionist Temporal Classification)
  
- **IndicWav2Vec Hindi** (Hindi):
  - Same architecture as Gujarati model
  - Fine-tuned for Hindi language
  
- **Audio Processing** (torchaudio + pydub):
  - Sample rate conversion to 16kHz
  - Mono channel conversion
  - Minimum length validation (400 samples)
  - Padding for short audio (<1600 samples)

### **Machine Learning & NLP Libraries**
- **Sentence Transformers 5.1.1**: High-level API for sentence embeddings
- **Transformers 4.56.2**: Hugging Face model loading and tokenization
- **scikit-learn 1.7.2**: TF-IDF vectorization and cosine similarity
- **PyTorch 2.8.0**: Deep learning framework for model inference
- **NumPy 2.3.3**: Numerical computations and array operations
- **SciPy 1.16.2**: Sparse matrix operations for TF-IDF

### **Frontend Stack**
- **HTML5/CSS3**: Semantic markup and styling
- **JavaScript (Vanilla)**: Client-side logic and API communication
- **TailwindCSS (CDN)**: Utility-first CSS framework
- **Marked.js**: Markdown parsing and rendering
- **FontAwesome 6.0.0**: Icon library
- **Inter Font**: Google Fonts for typography

### **Supporting Libraries**
- **Pillow 11.3.0**: Image processing for OCR preprocessing
- **uuid**: Unique identifier generation for sessions and tasks
- **threading**: Concurrent processing for OCR and embedding generation
- **gc**: Garbage collection for memory management
- **hashlib**: MD5 hashing for PDF deduplication
- **json/pickle**: Data serialization and persistence

---

## 📂 Project Structure

```
Multilingual-RAG-Chatbot/
│
├── app.py                          # Main Flask application (547 lines)
│   ├── Route handlers (/upload, /ask, /transcribe, etc.)
│   ├── Session management
│   ├── Threading orchestration
│   └── Metadata caching
│
├── scripts/
│   ├── __init__.py                 # Package initialization
│   ├── pdf_ocr.py                  # PDF text extraction & OCR (276 lines)
│   │   ├── get_pdf_hash()          # MD5 hash for deduplication
│   │   ├── preprocess_image()      # Image enhancement pipeline
│   │   ├── extract_native_text()   # PyMuPDF text extraction
│   │   ├── is_image_page()         # Image-heavy page detection
│   │   ├── extract_text_ocr_streaming()  # Main OCR pipeline
│   │   └── ocr_worker()            # Background thread worker
│   │
│   ├── embedding_rag.py            # RAG pipeline (377 lines)
│   │   ├── init_embedding()        # Load LaBSE model
│   │   ├── preprocess_text()       # Unicode normalization
│   │   ├── detect_sentence_boundaries()  # Multi-language sentence splitting
│   │   ├── create_chunks_streaming()     # Token-aware chunking
│   │   ├── create_vector_store_streaming()  # Embedding + FAISS index
│   │   ├── hybrid_search()         # Dense + sparse retrieval
│   │   ├── rerank_with_cross_encoder()    # Multi-factor reranking
│   │   └── retrieve_chunks()       # Main retrieval pipeline
│   │
│   ├── embedding_rag2.py           # Alternative RAG implementation
│   │   └── (Simplified chunking & search logic)
│   │
│   ├── gemma_api.py                # LLM integration (71 lines)
│   │   ├── start_ollama()          # Ollama service management
│   │   ├── detect_language()       # Unicode-based language detection
│   │   ├── build_enhanced_prompt() # Multilingual prompt engineering
│   │   └── LANGUAGE_PROMPTS        # Hindi/Gujarati/English templates
│   │
│   ├── speech_to_text.py           # Voice recognition (86 lines)
│   │   ├── SpeechConverter class   # Model management
│   │   ├── load_models()           # Lazy loading of STT models
│   │   └── transcribe()            # Audio-to-text conversion
│   │
│   ├── task_manager.py             # Task state tracking (4 lines)
│   │   ├── tasks dict              # In-memory task storage
│   │   └── tasks_lock              # Thread-safe access
│   │
│   └── logger_config.py            # Logging configuration (15 lines)
│       └── setup_logger()          # File-based logging setup
│
├── templates/
│   └── index.html                  # Web interface (899 lines)
│       ├── Sidebar navigation
│       ├── Chat message area
│       ├── Input area with voice button
│       ├── Document upload modal
│       ├── Real-time streaming display
│       └── Progress indicators
│
├── chunks_store/                   # Cached RAG data
│   ├── metadata.json               # Document metadata cache
│   ├── {hash}_chunks.pkl           # Pickled chunk data
│   ├── {hash}_chunks.json          # JSON chunk data
│   ├── {hash}_vectors.index        # FAISS vector index
│   ├── {hash}_tfidf_matrix.npz     # Sparse TF-IDF matrix
│   └── {hash}_tfidf_vectorizer.pkl # TF-IDF vectorizer
│
├── extracted_texts/                # Extracted text files
│   └── {timestamp}_{filename}.pdf.txt
│
├── uploads/                        # Temporary PDF uploads
│
├── flask_session/                  # Server-side session data
│
├── Debug_logs/                     # Application logs
│   └── app_debug_{YYYYMMDD_HHMM}.log
│
├── PDFs/                           # Sample documents
│   ├── Class-10-Gujarati.pdf
│   ├── Class-10-Hindi.pdf
│   └── Class-10-History.pdf
│
├── Models/                         # Local ML models (not in repo)
│   ├── LaBSE/                      # Sentence embeddings
│   ├── whisper_large_v3_turbo/     # English STT
│   ├── indicwav2vec_hindi/         # Hindi STT
│   └── indicwav2vec_v1_gujarati/   # Gujarati STT
│
├── requirements.txt                # Python dependencies (96 packages)
├── README.md                       # Project documentation
└── RAG_Chatbot_demo.mp4           # Demo video
```

---

## 🔄 Complete Workflow

### **Phase 1: Application Startup**

```
1. Load Configuration
   ├── Set up upload/extract/chunks directories
   ├── Initialize Flask session (filesystem backend)
   └── Locate Tesseract OCR binary

2. Load Metadata Cache
   └── Read chunks_store/metadata.json
       └── Restore document registry (hash → metadata mapping)

3. Initialize Embedding Model
   └── Load LaBSE from Models/LaBSE
       ├── Set offline mode (HF_HUB_OFFLINE=1)
       ├── Configure max sequence length (512)
       └── Move to GPU if available (CUDA)

4. Start Ollama Service
   └── Check localhost:11434/api/tags
       └── If unavailable → Launch ollama serve subprocess

5. Start Flask Server
   └── Listen on 0.0.0.0:5000 (threaded mode)
```

---

### **Phase 2: PDF Upload & Processing**

#### **Step 2.1: File Upload**
```
User uploads PDF via /upload endpoint
    │
    ├─→ Validate file (PDF extension check)
    ├─→ Generate timestamped filename
    ├─→ Save to uploads/ directory
    ├─→ Compute MD5 hash (get_pdf_hash)
    │   └─→ Read file in 4KB chunks
    │   └─→ Update MD5 hash incrementally
    └─→ Create task_id (UUID v4)
```

#### **Step 2.2: Cache Check**
```
Check if pdf_hash exists in pdf_metadata
    │
    ├─→ YES (Cached Document):
    │   ├─→ Copy cached text to new txt_path
    │   ├─→ Load existing chunks & FAISS index
    │   ├─→ Attach to current session
    │   └─→ Return immediately (skip OCR)
    │
    └─→ NO (New Document):
        └─→ Proceed to Phase 2.3
```

#### **Step 2.3: OCR Text Extraction** (Background Thread)
```
ocr_worker() starts in daemon thread
    │
    ├─→ Update task status: "Starting..."
    │
    ├─→ extract_text_ocr_streaming()
    │   │
    │   ├─→ Open PDF with PyMuPDF (fitz.open)
    │   │
    │   ├─→ For each page:
    │   │   │
    │   │   ├─→ Try native text extraction (extract_native_text)
    │   │   │   ├─→ Parse text blocks from PDF structure
    │   │   │   ├─→ Filter irrelevant text (is_text_relevant)
    │   │   │   │   ├─→ Minimum 10 chars
    │   │   │   │   ├─→ Minimum 2 words
    │   │   │   │   ├─→ Minimum 5 unique chars
    │   │   │   │   └─→ 60%+ alphanumeric
    │   │   │   └─→ If >50 chars → Write to .txt file
    │   │   │
    │   │   └─→ If insufficient native text:
    │   │       │
    │   │       ├─→ Check if image-heavy page (is_image_page)
    │   │       │   └─→ Calculate image area coverage (>70%)
    │   │       │       └─→ Skip OCR if mostly images
    │   │       │
    │   │       └─→ Perform OCR:
    │   │           ├─→ Render page to pixmap (300 DPI, PNG)
    │   │           ├─→ Preprocess image:
    │   │           │   ├─→ Convert to grayscale
    │   │           │   ├─→ Enhance contrast (2.0x)
    │   │           │   ├─→ Enhance sharpness (1.5x)
    │   │           │   ├─→ Apply median filter (3x3)
    │   │           │   └─→ Adaptive thresholding
    │   │           ├─→ Run Tesseract OCR
    │   │           │   └─→ Languages: guj+hin+eng
    │   │           │   └─→ OEM 3, PSM 6
    │   │           ├─→ Validate extracted text
    │   │           └─→ Write to .txt file
    │   │
    │   └─→ Validate final text (>100 chars)
    │
    └─→ Update progress: 85% complete
```

#### **Step 2.4: Language Detection**
```
detect_language(sample_text)
    │
    ├─→ Count Devanagari chars (U+0900 to U+097F)
    │   └─→ If >10% → Language = Hindi
    │
    ├─→ Count Gujarati chars (U+0A80 to U+0AFF)
    │   └─→ If >10% → Language = Gujarati
    │
    └─→ Otherwise → Language = English
```

#### **Step 2.5: Vector Store Creation** (if embedding model available)
```
create_vector_store_streaming()
    │
    ├─→ create_chunks_streaming() - Smart Chunking
    │   │
    │   ├─→ Load tokenizer from LaBSE model
    │   ├─→ Read & preprocess text (NFC normalization)
    │   ├─→ Detect sentence boundaries:
    │   │   ├─→ Danda (।॥) for Hindi/Sanskrit
    │   │   ├─→ Ethiopic (።), Khmer (។), Arabic (۔)
    │   │   ├─→ CJK (。！？)
    │   │   └─→ Standard (.!?) + capitalization
    │   │
    │   └─→ Build chunks (token-aware):
    │       ├─→ CHUNK_SIZE = 256 tokens
    │       ├─→ CHUNK_OVERLAP = 64 tokens
    │       ├─→ For each sentence:
    │       │   ├─→ Encode sentence → count tokens
    │       │   ├─→ If sentence > 256 tokens → Split by words
    │       │   ├─→ If adding sentence exceeds limit → Emit chunk
    │       │   │   └─→ Preserve overlap (last sentences)
    │       │   └─→ Add to current chunk
    │       └─→ Yield chunk dict:
    │           └─→ {text, chunk_id, start_pos, end_pos}
    │
    ├─→ Encode chunks in batches (BATCH_SIZE=32)
    │   └─→ embedding_model.encode()
    │       ├─→ Normalize embeddings (L2 norm)
    │       ├─→ Convert to float32
    │       └─→ Move to CPU
    │
    ├─→ Build FAISS index
    │   ├─→ Create IndexFlatIP(dim=768)
    │   ├─→ Wrap in IndexIDMap
    │   └─→ Add embeddings with sequential IDs
    │
    ├─→ Build TF-IDF index
    │   ├─→ Fit TfidfVectorizer on all chunk texts
    │   │   ├─→ char_wb analyzer, ngrams 1-3
    │   │   ├─→ max_features=10000
    │   │   └─→ sublinear_tf=True
    │   └─→ Store sparse matrix
    │
    └─→ Save to disk (chunks_store/)
        ├─→ {hash}_chunks.pkl (pickle)
        ├─→ {hash}_chunks.json (human-readable)
        ├─→ {hash}_vectors.index (FAISS)
        ├─→ {hash}_tfidf_matrix.npz (sparse)
        └─→ {hash}_tfidf_vectorizer.pkl (pickle)
```

#### **Step 2.6: Metadata Update**
```
Update pdf_metadata dictionary:
    {
        "pdf_hash": {
            "filename": "original_name.pdf",
            "txt_path": "extracted_texts/...",
            "detected_language": "hindi|gujarati|english",
            "cached_at": "ISO timestamp",
            "last_accessed": "ISO timestamp",
            "access_count": 1,
            "chunk_count": 142
        }
    }
    └─→ Save to chunks_store/metadata.json
```

---

### **Phase 3: Question Answering (RAG Pipeline)**

#### **Step 3.1: Receive Question**
```
POST /ask
    │
    ├─→ Extract: question, session_id, pdf_hash
    ├─→ Retrieve document metadata
    └─→ Validate document exists
```

#### **Step 3.2: RAG Retrieval** (if embedding model active)
```
retrieve_chunks(question, vector_store, chunks, embedding_model)
    │
    ├─→ preprocess_text(query)
    │   └─→ NFC normalization, whitespace cleanup
    │
    ├─→ hybrid_search() - Dual Retrieval
    │   │
    │   ├─→ Dense Retrieval (Semantic)
    │   │   ├─→ augment_query(query)
    │   │   │   ├─→ Original query
    │   │   │   ├─→ Normalized version (remove special chars)
    │   │   │   └─→ Focused keywords (if 3+ terms)
    │   │   │
    │   │   ├─→ Encode all variations → Average embeddings
    │   │   │
    │   │   ├─→ FAISS search (top_k * 5 = 100 candidates)
    │   │   │   └─→ Inner product similarity
    │   │   │
    │   │   └─→ Min-max normalize scores
    │   │
    │   ├─→ Sparse Retrieval (Lexical)
    │   │   ├─→ Load TF-IDF index
    │   │   ├─→ Transform query to TF-IDF vector
    │   │   ├─→ Cosine similarity with all chunks
    │   │   └─→ Normalize scores
    │   │
    │   └─→ Combine Scores
    │       └─→ final_score = 0.7 * dense + 0.3 * sparse
    │           └─→ HYBRID_ALPHA = 0.7
    │
    ├─→ rerank_with_cross_encoder() - Multi-Factor Reranking
    │   │
    │   ├─→ For each candidate chunk:
    │   │   ├─→ Compute cosine similarity (query ↔ chunk)
    │   │   ├─→ Calculate term overlap:
    │   │   │   └─→ |query_terms ∩ chunk_terms| / |query_terms|
    │   │   ├─→ Check exact phrase match:
    │   │   │   └─→ If query in chunk → +0.3 bonus
    │   │   │
    │   │   └─→ final_score = (similarity × 0.5) + 
    │   │                      (term_overlap × 0.3) + 
    │   │                      (initial_score × 0.1) + 
    │   │                      (phrase_bonus)
    │   │
    │   ├─→ Filter low-quality matches:
    │   │   └─→ Skip if similarity < 0.05 AND term_overlap < 0.1
    │   │
    │   └─→ Sort by final_score (descending)
    │       └─→ Return top 7 (RERANK_TOP_K)
    │
    └─→ Build context string
        └─→ Format: "[Section N - Relevance: 0.XX]\n{chunk_text}"
```

#### **Step 3.3: Fallback (if RAG fails or low similarity)**
```
If no chunks retrieved OR top similarity ≤ 0:
    │
    └─→ Load full document text
        ├─→ Read extracted_texts/{timestamp}.txt
        └─→ Truncate to MAX_CONTEXT_LENGTH (150,000 chars)
```

#### **Step 3.4: Prompt Engineering**
```
build_enhanced_prompt(question, context, language, is_rag)
    │
    ├─→ Select language template:
    │   ├─→ Hindi: SYSTEM prompt in Devanagari
    │   ├─→ Gujarati: SYSTEM prompt in Gujarati script
    │   └─→ English: SYSTEM prompt in English
    │
    ├─→ Format context:
    │   ├─→ If RAG: Use raw context (preserves section markers)
    │   └─→ If full doc: Clean whitespace, limit to 100 lines
    │
    └─→ Assemble prompt:
        """
        {system_prompt}
        
        {instruction}
        Question: {question}
        
        ==== DOCUMENT CONTEXT ====
        {formatted_context}
        ==== END OF CONTEXT ====
        
        Answer:
        """
```

#### **Step 3.5: LLM Generation (Streaming)**
```
POST http://localhost:11434/api/generate
    │
    ├─→ Payload:
    │   {
    │       "model": "gemma3:4b",
    │       "prompt": "...",
    │       "stream": true,
    │       "options": {
    │           "temperature": 0.3,
    │           "num_predict": 800,
    │           "top_k": 40,
    │           "top_p": 0.9,
    │           "repeat_penalty": 1.1,
    │           "seed": 42
    │       }
    │   }
    │
    ├─→ Stream response chunks (SSE)
    │   ├─→ Parse each JSON line
    │   ├─→ Extract 'response' field
    │   ├─→ Track token count & timing
    │   └─→ Yield tokens to frontend
    │
    ├─→ Measure performance:
    │   ├─→ First token latency
    │   ├─→ Total generation time
    │   └─→ Tokens per second
    │
    └─→ Validate response
        └─→ If <20 chars or empty → Use fallback message
```

---

### **Phase 4: Speech-to-Text (Voice Input)**

```
POST /transcribe
    │
    ├─→ Receive audio file + language
    │
    ├─→ Save to temporary .wav file
    │
    ├─→ Load audio with torchaudio
    │   ├─→ Validate length (≥400 samples)
    │   ├─→ Resample to 16kHz if needed
    │   ├─→ Convert to mono
    │   └─→ Pad if too short (<1600 samples)
    │
    ├─→ Select model based on language:
    │   ├─→ English → Whisper Large V3 Turbo
    │   │   └─→ Extract input features
    │   │   └─→ Generate predicted IDs
    │   │   └─→ Batch decode to text
    │   │
    │   └─→ Hindi/Gujarati → IndicWav2Vec
    │       └─→ Extract input values
    │       └─→ Forward pass → logits
    │       └─→ Argmax → predicted IDs
    │       └─→ Batch decode to text
    │
    └─→ Return transcription
```

---

### **Phase 5: Caching & Session Management**

#### **Document Caching**
```
Cache Key: PDF MD5 hash
    │
    ├─→ Stores:
    │   ├─→ Extracted text file path
    │   ├─→ Chunks (pickle + JSON)
    │   ├─→ FAISS vector index
    │   ├─→ TF-IDF matrix & vectorizer
    │   └─→ Metadata (language, access count, timestamps)
    │
    └─→ Benefits:
        ├─→ Skip OCR for re-uploaded documents
        ├─→ Instant vector store loading
        └─→ Track document usage statistics
```

#### **Session Management**
```
Flask-Session (filesystem backend)
    │
    ├─→ Session data:
    │   ├─→ session_id (UUID)
    │   ├─→ txt_filepath (extracted text path)
    │   ├─→ original_filename
    │   └─→ pdf_hash
    │
    ├─→ In-memory stores (per session):
    │   ├─→ vector_stores[session_id] = FAISS index
    │   └─→ chunk_stores[session_id] = chunk list
    │
    └─→ Cleanup (/clear endpoint):
        ├─→ Remove session from memory
        ├─→ Clear Flask session
        └─→ Trigger garbage collection
```

---

## 🔧 Key Algorithms & Techniques

### **1. Hybrid Search (Dense + Sparse)**
- **Dense (Semantic)**: LaBSE embeddings capture meaning across languages
- **Sparse (Lexical)**: TF-IDF with character n-grams handles exact matches
- **Combination**: Weighted sum (70% dense, 30% sparse)
- **Advantage**: Balances semantic understanding with keyword precision

### **2. Multi-Factor Reranking**
Combines four signals:
1. **Cosine Similarity** (50%): Semantic relevance
2. **Term Overlap** (30%): Keyword matching ratio
3. **Initial Hybrid Score** (10%): Retrieval confidence
4. **Phrase Bonus** (0.3 if exact match): Exact phrase presence

### **3. Smart Chunking**
- **Token-aware**: Uses LaBSE tokenizer for accurate size calculation
- **Sentence-boundary respect**: Splits on language-specific punctuation
- **Overlap strategy**: 64-token overlap maintains context across chunks
- **Fallback handling**: Long sentences split by words

### **4. Query Augmentation**
Creates multiple query variations:
1. Original query
2. Normalized version (special chars removed)
3. Focused keywords (if query has 3+ terms)

All variations are encoded and averaged for robust retrieval.

### **5. Image Preprocessing for OCR**
Pipeline enhances image quality before Tesseract:
- Grayscale → Contrast → Sharpness → Denoise → Binarize
- Results in cleaner text extraction, especially for scanned documents

### **6. Language Detection**
Fast Unicode-range based detection:
- No ML model needed
- Counts characters in language-specific Unicode blocks
- 10% threshold prevents false positives
- Supports mixed-language documents

---

## 🌐 Multilingual Support

### **Supported Languages**
| Language | Script | Unicode Range | STT Model | Prompt Template |
|----------|--------|---------------|-----------|-----------------|
| English | Latin | Basic Latin | Whisper Large V3 Turbo | English |
| Hindi | Devanagari | U+0900 to U+097F | IndicWav2Vec Hindi | Hindi |
| Gujarati | Gujarati | U+0A80 to U+0AFF | IndicWav2Vec Gujarati | Gujarati |

### **Cross-Language Capabilities**
- **LaBSE embeddings**: Language-agnostic, enabling cross-lingual retrieval
- **Example**: Ask question in English about Hindi document → Works seamlessly
- **Prompt localization**: System instructions in user's query language
- **Response language**: Matches the language of the question

---

## 📊 Performance Metrics

### **Logging & Monitoring**
The application logs comprehensive metrics:
- **Upload Processing**: File size, hash, task creation
- **OCR Progress**: Per-page processing status
- **Vector Store Creation**: Chunk count, batch processing
- **Query Performance**:
  - First token latency (time to first response byte)
  - Total generation time
  - Tokens per second throughput
  - RAG activation status (yes/no)
  - Retrieved chunk count & similarity scores
- **Session Management**: Load/clear events, cache hits/misses

### **Optimization Strategies**
1. **Batch Processing**: Embeddings encoded in batches of 32
2. **Memory Management**: Explicit garbage collection (gc.collect())
3. **Lazy Loading**: Speech models loaded on first use
4. **Offline Mode**: All models loaded locally (no network calls)
5. **Threaded Flask**: Concurrent request handling
6. **Streaming Responses**: Real-time token delivery via SSE

---

## 🔐 Data Flow & Security

### **Data Flow**
```
User → Upload PDF → Server saves to uploads/
                  → OCR extracts text to extracted_texts/
                  → Embeddings saved to chunks_store/
                  → Metadata updated in metadata.json
                  → Original PDF deleted after processing

User → Ask Question → Server loads context (RAG or full doc)
                    → Sends to Ollama (local)
                    → Streams response back
                    → No external API calls (fully local)
```

### **Security Considerations**
- **Local Processing**: All ML models run locally (no cloud APIs)
- **Session Isolation**: Each user gets unique session_id
- **File Validation**: PDF extension check on upload
- **Text Filtering**: OCR output validated for relevance
- **Thread Safety**: Locks for shared resources (metadata, vector stores)

---

## 🚀 Deployment Requirements

### **System Requirements**
- **Python**: 3.10+
- **RAM**: 8GB minimum (16GB recommended for model loading)
- **Storage**: 10GB+ (for models: LaBSE ~1.5GB, Whisper ~3GB, IndicWav2Vec ~2GB each)
- **GPU** (optional): CUDA-compatible for acceleration

### **External Dependencies**
1. **Ollama**: Must be installed and running
   - Download: https://ollama.com/download
   - Model: `ollama pull gemma3:4b`

2. **Tesseract OCR**: Must be installed on system
   - Windows: `C:\Program Files\Tesseract-OCR\tesseract.exe`
   - Linux: `sudo apt install tesseract-ocr`
   - Languages: `tesseract-ocr-guj`, `tesseract-ocr-hin`

### **Model Downloads**
All models stored locally in `Models/` directory:
- LaBSE (from HuggingFace)
- Whisper Large V3 Turbo
- IndicWav2Vec Hindi
- IndicWav2Vec Gujarati

---

## 🎯 API Endpoints

| Endpoint | Method | Purpose | Response |
|----------|--------|---------|----------|
| `/` | GET | Serve web interface | HTML page |
| `/upload` | POST | Upload PDF for processing | `{task_id, filename, cached, rag_enabled}` |
| `/process-status` | GET (SSE) | Stream OCR progress | Server-sent events |
| `/ask` | POST (SSE) | Ask question, stream answer | Text stream |
| `/transcribe` | POST | Convert speech to text | `{text, language}` |
| `/clear` | POST | Clear session data | `{success: true}` |
| `/get-documents` | GET | List cached documents | `{documents: [...]}` |
| `/load-document` | POST | Load cached document | `{filename, language, rag_enabled}` |

---

## 💡 Key Features & Innovations

### **1. Intelligent Document Processing**
- Dual extraction: Native text + OCR fallback
- Image-heavy page detection (skip unnecessary OCR)
- Advanced image preprocessing pipeline
- Multi-language OCR in single pass (guj+hin+eng)

### **2. Production-Ready RAG**
- Hybrid retrieval (semantic + lexical)
- Multi-factor reranking
- Query augmentation for robustness
- Token-aware chunking with overlap
- Fallback to full document if RAG fails

### **3. True Multilingual Support**
- Language-agnostic embeddings (LaBSE)
- Language-specific STT models
- Localized prompt templates
- Cross-lingual query-document matching

### **4. Performance Optimizations**
- Document caching via MD5 hashing
- Batch embedding generation
- In-memory vector stores per session
- Lazy model loading
- Garbage collection for memory management

### **5. User Experience**
- Real-time streaming responses
- Voice input support
- Progress indicators for long operations
- Session persistence
- Document history & quick reload

---

## 🔍 Troubleshooting & Debugging

### **Common Issues**

**Ollama Not Running**
- Symptom: 503 error on /ask
- Fix: `ollama serve` or restart Ollama service

**Tesseract Not Found**
- Symptom: OCR fails, limited text extraction
- Fix: Install Tesseract and verify path in logs

**Model Loading Failures**
- Symptom: RAG disabled, embedding_model = None
- Fix: Verify Models/LaBSE directory exists with valid files

**Memory Issues**
- Symptom: Out of memory errors
- Fix: Reduce BATCH_SIZE, clear unused sessions, enable GPU

**Low Similarity Scores**
- Symptom: RAG not activated, falling back to full doc
- Fix: Check chunk quality, adjust HYBRID_ALPHA or reranking weights

---

## 📈 Future Enhancement Opportunities

1. **Advanced RAG**: Add cross-encoder reranker model
2. **Multi-turn Conversations**: Implement conversation history
3. **Document Comparison**: Cross-document querying
4. **Citation System**: Return source references with answers
5. **Async Processing**: Celery/RQ for background tasks
6. **Database Integration**: PostgreSQL for metadata
7. **User Authentication**: Multi-user support
8. **Analytics Dashboard**: Query analytics & usage metrics
9. **Model Switching**: Support multiple LLMs
10. **Mobile Optimization**: Responsive design improvements

---

## 📝 Summary

This Multilingual RAG Chatbot is a **fully local, production-grade document QA system** that combines:
- **Advanced OCR** with image preprocessing
- **Hybrid semantic-lexical search** for accurate retrieval
- **Multi-factor reranking** for relevance optimization
- **True multilingual support** across English, Hindi, and Gujarati
- **Voice input** with language-specific STT models
- **Smart caching** for instant document reloading
- **Real-time streaming** for responsive UX
- **Comprehensive logging** for monitoring and debugging

All processing happens **locally** with no external API dependencies (except Ollama), making it suitable for **privacy-sensitive, offline deployments**.

---

*Document generated from codebase analysis - May 2026*
