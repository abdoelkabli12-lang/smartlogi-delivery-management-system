import httpx

from app.core.config import settings
from app.modules.chatbot.schemas import ChatCompletionResponse, ChatRequest

url = f"{settings.LLM_API_URL.rstrip('/')}/chat/completions"

async def create_chat_completion(chat_request: ChatRequest) -> ChatCompletionResponse:
    headers: dict[str, str] = {}
    if settings.LLM_API_KEY:
        headers["Authorization"] = f"Bearer {settings.LLM_API_KEY}"

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            url,
            headers=headers,
            json=chat_request.model_dump(exclude_none=True),
        )
        response.raise_for_status()
        return ChatCompletionResponse.model_validate(response.json())