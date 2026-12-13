# LawConnect – System Architecture

## 1. Architecture Overview

LawConnect follows a modular architecture consisting of:

1. Frontend
2. Flask Backend
3. Database
4. RAG Pipeline
5. AI Model Integrations

## 2. Frontend

Location: `frontend/`

Responsibilities:
- Display web pages.
- Handle user interactions.
- Collect user inputs.
- Send HTTP requests to Flask APIs.
- Display backend responses.

Technologies:
- HTML
- CSS
- JavaScript

## 3. Backend

Location: `backend/`

Framework: Python Flask

Responsibilities:
- Handle incoming requests.
- Process application logic.
- Communicate with the database.
- Manage document operations.
- Integrate AI and RAG modules.

## 4. Backend Modules

| Module | Responsibility |
|---|---|
| routes/ | API endpoints |
| models/ | Database models |
| services/ | Business logic |
| rag/ | Document retrieval pipeline |
| ai_models/ | AI integrations |
| utils/ | Reusable utilities |

## 5. Frontend and Backend Communication

The frontend communicates with Flask through HTTP requests.

Example:

Frontend → POST /api/auth/login → Flask Backend → Database → JSON Response → Frontend

## 6. RAG Architecture

Planned workflow:

Legal Document
    ↓
Document Loading
    ↓
Text Extraction
    ↓
Text Chunking
    ↓
Embedding Generation
    ↓
Vector Storage
    ↓
Relevant Information Retrieval
    ↓
AI Model
    ↓
Generated Response

## 7. AI Integration

AI models will be integrated through separate Python modules.

The application will use a modular approach so different AI models can be connected and managed independently.

## 8. Current Implementation Status

- Flask environment: Set up
- Backend structure: Created
- Frontend integration: Pending
- Database integration: Pending
- RAG implementation: Pending
- AI integration: Pending