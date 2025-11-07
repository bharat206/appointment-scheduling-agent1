# Appointment Scheduling Agent

Minimal reference implementation of the Assessment "Medical Appointment Scheduling Agent".
This project focuses on a FastAPI backend with a mock Calendly API, a simple RAG FAQ module, and scheduling tools.
It is intentionally compact so you can run and extend it quickly.

## Structure
```
appointment-scheduling-agent/
├── README.md
├── .env.example
├── requirements.txt
├── backend/
│   ├── main.py
│   ├── agent/
│   │   ├── scheduling_agent.py
│   │   └── prompts.py
│   ├── rag/
│   │   ├── faq_rag.py
│   │   └── vector_store.py
│   ├── api/
│   │   ├── chat.py
│   │   └── calendly_integration.py
│   ├── tools/
│   │   ├── availability_tool.py
│   │   └── booking_tool.py
│   └── models/
│       └── schemas.py
├── data/
│   ├── clinic_info.json
│   └── doctor_schedule.json
└── tests/
    └── test_agent.py
```

## Quick start (local, mock Calendly)
1. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
2. Run the FastAPI app:
```bash
uvicorn backend.main:app --reload --port 8000
```
3. Endpoints:
- `GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=consultation`
- `POST /api/calendly/book` with JSON body (see sample in data/doctor_schedule.json and tests/test_agent.py)
- `POST /api/chat` (simple conversational entrypoint)

## Notes
- This is a reference implementation with a mock Calendly API and a simple keyword-based RAG.
- Replace the RAG and LLM parts with real embeddings/LLM provider (OpenAI etc.) if required.
- See .env.example for configuration placeholders.