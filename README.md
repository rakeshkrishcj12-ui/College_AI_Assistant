# 🎓 AI-Powered Multilingual College Website Assistant

An AI-powered college information assistant that helps students and visitors find information from official college websites using natural-language questions.

The application crawls college webpages, extracts information from PDF documents, creates a searchable knowledge base, and generates context-aware responses using Google Gemini.

## ✨ Key Features

- **Website Crawling:** Extracts information from public college websites.
- **PDF Extraction:** Retrieves text from linked PDF documents.
- **Multilingual Embeddings:** Uses a multilingual Sentence Transformers model for semantic search.
- **Vector Database:** Stores and retrieves relevant information using ChromaDB.
- **AI-Powered Responses:** Uses Google Gemini to generate answers from retrieved college information.
- **Source References:** Displays relevant webpage and PDF sources.
- **College-Specific Knowledge Bases:** Maintains separate information using unique college identifiers.
- **Interactive Chat Interface:** Built using Streamlit.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Web Crawling | Requests, BeautifulSoup |
| PDF Extraction | PyMuPDF |
| Text Embeddings | Sentence Transformers |
| Embedding


## Application Screenshots

### 1. Application Home Screen
![Application Home Screen](screenshots/home.png)

### 2. Website Validation and Knowledge Base
![Website Setup](screenshots/website_setup.png)

### 3. English Chatbot Response
![English Chatbot Response](screenshots/english_response.png)

### 4. Tamil Chatbot Response
![Tamil Chatbot Response](screenshots/tamil_response.png)
