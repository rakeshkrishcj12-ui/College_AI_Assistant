# Testing Report – AI-Powered Multilingual College Website Assistant

## 1. Introduction

This document describes the testing approach used to validate the AI-Powered Multilingual College Website Assistant.

The project uses Pytest for automated testing of individual backend modules and integration-related functionality.

## 2. Testing Objectives

- Verify URL validation and rejection of unsafe addresses.
- Test webpage crawling and content extraction.
- Verify PDF text extraction.
- Validate text cleaning and chunking.
- Test multilingual embedding generation.
- Verify vector storage and retrieval.
- Validate the RAG retrieval pipeline.
- Check Gemini API integration.

## 3. Testing Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| Python | 3.12.10 |
| Test Framework | Pytest |
| Vector Database | ChromaDB |
| Embedding Library | Sentence Transformers |
| AI Integration | Google Gemini |
| IDE | Visual Studio Code |

## 4. Test Modules

| Test File | Module Tested | Testing Focus |
|---|---|---|
| test_url_validator.py | URL Validation | URL format and restricted addresses |
| test_crawler.py | Website Crawler | Webpage and PDF discovery |
| test_pdf_extractor.py | PDF Extraction | PDF text extraction |
| test_text_processor.py | Text Processing | Cleaning and chunk splitting |
| test_embeddings.py | Embeddings | Vector generation |
| test_vector_store.py | Vector Database | Document storage and retrieval |
| test_rag_pipeline.py | RAG Pipeline | Relevant context retrieval |
| test_gemini.py | Gemini Client | AI response generation |

## 5. Test Execution

Run all automated tests:

```bash
python -m pytest -v
```

Run the test suite without the external Gemini API test:

```bash
python -m pytest -v --ignore=tests/test_gemini.py
```

The second command is useful when the Gemini service is temporarily unavailable.

## 6. Recorded Test Results

During development, the following results were observed:

| Test Area | Recorded Result |
|---|---|
| URL Validation | 5 tests passed |
| Website Crawler | 4 tests passed |
| PDF Extraction | 2 tests passed |
| Text Processing | 7 tests passed |
| Embeddings | 2 tests passed |
| Vector Store | 3 tests passed |
| RAG Pipeline | 3 tests passed |
| Gemini API | Passed in an earlier run; intermittent 503 overload observed later |

**Important:** These are recorded module-level development results. They should not be interpreted as a single final successful full-suite run.

In one full-suite execution, 26 tests passed and the Gemini API test failed because the external service returned a 503 overload error.

## 7. Integration Testing

The application was tested using the official website of Guru Nanak College, Chennai:

https://gurunanakcollege.edu.in/

The integration workflow included:

1. Validating the college website URL.
2. Crawling college webpages.
3. Extracting information from linked PDF documents.
4. Generating text embeddings.
5. Storing information in ChromaDB.
6. Retrieving relevant college information.
7. Generating answers using Google Gemini.

### Example Questions Tested

- What is the name of the college?
- Where is the college located?
- What is the college address?
- என்ன கல்லூரியின் முகவரி?

English and Tamil responses were successfully generated during development when the Gemini service was available.

## 8. Known Issues and Limitations

- Gemini may temporarily return 503 service overload errors.
- Some questions may retrieve incomplete or less relevant information.
- A complete course catalogue may not be available in the crawled content.
- Website crawling may not discover every relevant page or PDF.
- Full 11-language support and voice functionality remain future implementation tasks.

## 9. Conclusion

The development tests demonstrate that the major backend components have been exercised individually and that an end-to-end college information retrieval workflow has been demonstrated.

Further testing is required for production readiness, complete multilingual coverage, voice functionality, security hardening, and reliability under different college websites.

---

**Project:** AI-Powered Multilingual College Website Assistant

**Testing Framework:** Pytest

**Python Version:** 3.12.10