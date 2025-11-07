from fastapi import APIRouter
from pydantic import BaseModel
from backend.agent.scheduling_agent import SchedulingAgent
from backend.rag.faq_rag import FAQRAG

router = APIRouter()
agent = SchedulingAgent()
rag = FAQRAG()

class ChatReq(BaseModel):
    message: str

@router.post("/chat")
def chat_endpoint(req: ChatReq):
    msg = req.message.lower()
    # simple detection: if message contains 'insurance' or 'hours' or 'parking' use RAG
    if any(k in msg for k in ["insurance","hours","parking","covid","cancel","policy"]):
        answer = rag.answer(req.message)
        return {"type":"faq","answer":answer}
    # booking intent detection (very naive)
    if any(k in msg for k in ["book","appointment","see the doctor","schedule","i need"]):
        return {"type":"booking","response": agent.start_conversation(req.message)}
    return {"type":"smalltalk","response":"I'm here to help — would you like to book an appointment or ask about the clinic?"}