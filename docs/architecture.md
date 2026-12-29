# System Architecture – AI-Powered Multilingual College Website Assistant

## 1. Project Overview

The AI-Powered Multilingual College Website Assistant is a Python-based application that retrieves information from college websites and generates context-aware responses to user questions.

The system uses a Retrieval-Augmented Generation (RAG) architecture, combining website crawling, PDF extraction, multilingual text embeddings, vector search, and Google Gemini.

The application interface is developed using Streamlit.

## 2. High-Level Architecture

The system follows this workflow:

```text
             USER
               |
               v
       Streamlit Interface
               |
               v
        URL Validation
               |
               v
        Website Crawler
               |
          +----+----+
          |         |
          v         v
      HTML Pages   PDF Files
          |         |
          v         v
      Text Extraction
          |         |
          +----+----+
               |
               v
         Text Cleaning
               |
               v
          Text Chunking
               |
               v
     Multilingual Embeddings
               |
               v
            ChromaDB
               |
               |
        User Question
               |
               v
       Query Embedding
               |
               v
       Semantic Retrieval
               |
               v
       Retrieved Context
               |
               v
          Gemini API
               |
               v
       Generated Answer
               |
               v
        Streamlit Chat
```

## 3. Technology Components

| Component | Technology | Responsibility |
|---|---|---|
| Frontend | Streamlit | User interface and chatbot |
| URL Validation | Python, Socket | Validate website addresses |
| Web Crawling | Requests, BeautifulSoup | Retrieve webpage content |
| PDF Processing | PyMuPDF | Extract PDF text |
| Text Processing | Python | Clean and split text |
| Embeddings | Sentence Transformers | Convert text into vectors |
| Vector Storage | ChromaDB | Store and search embeddings |
| Generative AI | Google Gemini | Generate contextual answers |
| Testing | Pytest | Validate application modules |

## 4. Backend Module Design

### 4.1 URL Validation – `url_validator.py`

Responsible for validating the college website URL before crawling.

Main responsibilities:

- Accept HTTP and HTTPS URLs.
- Check URL format and hostname.
- Reject localhost addresses.
- Reject private or restricted IP addresses.
- Return a normalized website URL.

### 4.2 Website Crawler – `crawler.py`

Responsible for collecting information from college websites.

Main responsibilities:

- Fetch webpages using HTTP requests.
- Extract page titles and readable text.
- Identify internal webpage links.
- Discover linked PDF documents.
- Crawl multiple pages within the selected website.
- Apply page and PDF download limits.

### 4.3 PDF Extraction – `pdf_extractor.py`

Uses PyMuPDF to extract text from PDF documents.

Main responsibilities:

- Open PDF files.
- Read text from individual pages.
- Preserve page-number markers in extracted text.

### 4.4 Text Processing – `text_processor.py`

Prepares extracted information for semantic search.

Main responsibilities:

- Remove unnecessary whitespace.
- Clean extracted text.
- Divide large documents into smaller chunks.
- Apply overlapping chunks to preserve context.

### 4.5 Embeddings – `embeddings.py`

Uses the multilingual Sentence Transformers model:

`paraphrase-multilingual-MiniLM-L12-v2`

Main responsibilities:

- Convert text into numerical vector representations.
- Generate embeddings for user questions.
- Support multilingual semantic similarity search.

### 4.6 Vector Database – `vector_store.py`

Uses ChromaDB for persistent vector storage.

Main responsibilities:

- Store text chunks and embeddings.
- Associate information with a college identifier.
- Retrieve relevant documents using semantic similarity.

### 4.7 RAG Pipeline – `rag_pipeline.py`

Responsible for retrieving relevant information from the vector database and preparing contextual prompts.

### 4.8 Gemini Client – `gemini_client.py`

Uses Google's GenAI Python SDK.

Main responsibilities:

- Connect to the Gemini API.
- Submit prompts for answer generation.
- Return generated responses.
- Retry certain temporary service errors.

### 4.9 College Pipeline – `college_pipeline.py`

Integrates the backend modules.

Main responsibilities:

- Generate unique college identifiers.
- Crawl college websites.
- Process webpage and PDF content.
- Generate and store embeddings.
- Retrieve relevant information.
- Prepare prompts and generate answers.
- Return answers and source references.

## 5. Data Storage Design

ChromaDB is used as the persistent vector database.

Each stored document contains:

- Unique document ID.
- Extracted text chunk.
- Vector embedding.
- College identifier.
- Original source URL.

The college identifier ensures that retrieval is restricted to the selected college's information.

The local database is stored under:

`data/chroma_db/`

## 6. Retrieval-Augmented Generation Workflow

The application uses the following RAG process:

1. A user enters a question.
2. The question is converted into a vector embedding.
3. ChromaDB searches for semantically similar document chunks.
4. Retrieved information is combined into a contextual prompt.
5. The prompt is submitted to Google Gemini.
6. Gemini generates an answer using the retrieved college information.
7. The application displays the answer and available source URLs.

The system instructs Gemini to answer in the same language as the user's question and avoid inventing unsupported information.

## 7. Frontend Workflow

The Streamlit interface provides four main interactions:

1. Enter and validate a college website URL.
2. Crawl the website and build the knowledge base.
3. Ask questions through the chatbot.
4. View the sources used for responses.

Chat history is maintained using Streamlit session state.

## 8. Configuration and Security

- Gemini API credentials are loaded from environment variables.
- The `.env` file is excluded from version control.
- Virtual environments and local vector databases are excluded from Git.
- URL validation blocks localhost and private IP addresses.
- PDF downloads have a configured size limit.

**Security limitation:** The current crawler is a prototype. Redirect validation, DNS rebinding protection, comprehensive SSRF protection, and additional untrusted-content safeguards are required before production deployment.

## 9. Current Limitations

- Full support for all 11 required Indian languages has not yet been implemented and verified.
- Voice input and speech output are not implemented.
- Website crawling may not discover every page or document.
- Search relevance depends on the extracted content and embedding similarity.
- Gemini responses depend on external API availability.
- Scanned PDFs may require OCR, which is not currently implemented.

## 10. Future Improvements

- Expand language support to all required Indian languages.
- Add speech recognition and text-to-speech.
- Improve retrieval ranking and document coverage.
- Add OCR support for scanned documents.
- Improve crawler security and performance.
- Introduce caching and cloud deployment.

---

**Project:** AI-Powered Multilingual College Website Assistant

**Architecture:** Retrieval-Augmented Generation (RAG)

**Primary Language:** Python