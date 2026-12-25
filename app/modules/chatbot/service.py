from app.modules.chatbot import repository
from app.modules.chatbot.schemas import ChatRequest, ChatResponse


async def chat(chat_request: ChatRequest) -> ChatResponse:
    completion = await repository.create_chat_completion(chat_request)
    if not completion.choices:
        raise ValueError("The LLM returned no chat completion choices")

    return ChatResponse(
        model=completion.model or chat_request.model,
        content=completion.choices[0].message.content,
    )