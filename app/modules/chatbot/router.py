from fastapi import APIRouter, HTTPException, status

from app.modules.chatbot import service
from app.modules.chatbot.schemas import ChatRequest, ChatResponse

chatbot_router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


@chatbot_router.post("/completions", response_model=ChatResponse)
async def create_chat_completion(
    chat_request: ChatRequest,
) -> ChatResponse:
    try:
        return await service.chat(chat_request)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(error),
        ) from error