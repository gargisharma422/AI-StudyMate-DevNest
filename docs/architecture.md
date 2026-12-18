# AI StudyMate – System Architecture

## Architecture Overview

The system follows a document-based Retrieval-Augmented Generation (RAG) workflow.

## System Architecture Diagram

```mermaid
flowchart TD
    A[Student / User] --> B[Streamlit Web Interface]
    B --> C[PDF Upload]
    C --> D[PDF Text Extraction - PyMuPDF]
    D --> E[Text Chunking]
    E --> F[Embedding Generation - Sentence Transformers]
    F --> G[Vector Storage - ChromaDB]
    
    H[Student Question] --> I[Query Embedding]
    I --> J[Relevant Chunk Retrieval]
    G --> J
    J --> K[LLM API]
    
    K --> L[Document-Based Q&A]
    K --> M[Simple Explanations and Summaries]
    K --> N[Quiz and Flashcard Generation]
    
    N --> O[Quiz Evaluation]
    O --> P[Progress Tracking - SQLite]
    P --> Q[Weak Topic Identification]
```

## Component Description

1. **Streamlit Interface:** Allows students to upload PDFs and interact with the application.
2. **PDF Extraction:** Extracts text and page numbers from uploaded documents.
3. **Text Chunking:** Divides extracted text into smaller meaningful sections.
4. **Embedding Generation:** Converts text into numerical representations.
5. **ChromaDB:** Stores embeddings and document metadata.
6. **Retrieval:** Finds relevant document chunks based on student questions.
7. **LLM API:** Generates answers using retrieved document content.
8. **Learning Features:** Provides explanations, summaries, quizzes, and flashcards.
9. **SQLite:** Stores quiz scores and weak-topic information.

## Grounding and Accuracy

The application will generate answers using relevant content from uploaded PDFs. Each answer should include its source filename and page reference. If the requested information is unavailable in the uploaded document, the application should clearly state that it could not find the information.

## Implementation Status

This architecture represents the planned final system. The initial FastAPI and PyPDF prototype has been tested; the remaining components are planned for development.