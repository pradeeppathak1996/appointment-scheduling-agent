# Appointment Scheduling Agent (Backend + RAG + Vector Store + Tools)
**This repository implements the backend portion of the Medical Appointment Scheduling Agent assessment.**
It follows the assessment specification provided by the user. See the uploaded assignment PDF for details. fileciteturn0file0

## What you get
- FastAPI backend implementing a conversational scheduling agent
- RAG pipeline for FAQs (vector store + embeddings abstraction)
- Calendly **mock** integration (easily switch to real Calendly by updating calendly_integration.py)
- Tools for availability lookup and booking
- Prompts and orchestration code for agent tool-calling
- Tests and examples
- `.env.example`, `requirements.txt`, and architecture diagram placeholder

## Quick start (local / development)
1. Create a Python 3.10+ venv and activate it.
2. Copy `.env.example` -> `.env` and set keys (OPENAI_API_KEY if using real LLM).
3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the API:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
5. Open `http://localhost:8000/docs` for the OpenAPI UI.

## Notes
- The mock Calendly endpoints are implemented for offline testing. To use real Calendly, replace calendar calls in `backend/api/calendly_integration.py` with HTTP calls to Calendly and set environment variables.
- The vector store included is an easy-to-run in-memory vector store; switch to Chroma/Pinecone/Qdrant by updating `backend/rag/vector_store.py` and `.env`.
