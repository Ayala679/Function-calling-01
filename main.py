from fastapi import FastAPI
from pydantic import BaseModel
from agent_service import run_agent

app = FastAPI()

class MessageRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_with_agent(request: MessageRequest):
    answer = await run_agent(request.message)
    return {"reply": answer}