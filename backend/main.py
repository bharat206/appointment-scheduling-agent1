from fastapi import FastAPI
from backend.api import chat, calendly_integration

app = FastAPI(title="Appointment Scheduling Agent - Mock")

app.include_router(calendly_integration.router, prefix="/api/calendly", tags=["calendly"])
app.include_router(chat.router, prefix="/api", tags=["chat"])

@app.get("/health")
def health():
    return {"status":"ok"}