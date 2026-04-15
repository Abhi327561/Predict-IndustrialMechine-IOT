from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]


class ChatResponse(BaseModel):
    response: str


@router.post("/chat", response_model=ChatResponse)
async def chat_with_ai(request: ChatRequest):
    user_query = request.messages[-1].content.lower()

    if "status" in user_query or "how is" in user_query:
        response = "All systems on Conveyor-07 are within normal parameters. Vibration: 4.1 mm/s, Temperature: 71°C. Failure probability is 43% — a visual inspection is recommended."
    elif "failure" in user_query or "predict" in user_query or "probability" in user_query:
        response = "Based on the last 24 hours of vibration data, there is a 43% probability of bearing wear. The vibration trend is rising (2.9 → 4.1 mm/s). I recommend scheduling maintenance within 48 hours."
    elif "maintenance" in user_query or "schedule" in user_query:
        response = "Last maintenance for Conveyor-07 was March 22, 2026. Given the current vibration trend, I recommend the next inspection within 48 hours. Tasks: lubrication, belt tension, and bearing inspection."
    elif "alert" in user_query or "warning" in user_query:
        response = "2 active alerts: [CRITICAL] Vibration Spike — predicted cause: bearing wear acceleration. [HIGH] Overheat — predicted cause: cooling valve drift."
    elif any(w in user_query for w in ["sensor", "temperature", "vibration", "sound"]):
        response = "Live sensor readings — Sound: 72 dB (threshold: 80), Vibration: 4.1 mm/s (threshold: 5.0), Temperature: 71°C (threshold: 75°C). All approaching but within limits."
    else:
        response = "I am PredictX AI, your industrial monitoring assistant. I can tell you about machine status, failure predictions, maintenance schedules, sensor readings, and active alerts. What would you like to know?"

    return ChatResponse(response=response)
