# AI StudyMate - System Architecture

## Architecture Flow

```mermaid
flowchart TD
    A[Student / User] --> B[Streamlit Web Interface]
    B --> C[FastAPI Backend]
    C --> D[PDF Upload]
    D --> E[PDF Text Extraction]
    E --> F[Page-wise Text]
    F --> G[Text Chunking]
    G --> H[Embedding Model]
    H --> I[Vector Database - FAISS]
    I --> J[Relevant Information Retrieval]
    J --> K[LLM]
    K --> L[Source-backed Question Answering]
    K --> M[Summaries and Explanations]
    K --> N[Quiz and Flashcard Generation]
    L --> O[Learning Interface]
    M --> O
    N --> O
    O --> P[SQLite Progress Tracking]
    P --> Q[Scores and Weak Topics]