from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    model: str = "qoriva-support"
    messages: list[ChatMessage] = Field(min_length=1)
    temperature: float | None = Field(default=None, ge=0, le=0.7)


class ChatResponse(BaseModel):
    model: str
    content: str


class ChatCompletionMessage(BaseModel):
    content: str


class ChatCompletionChoice(BaseModel):
    message: ChatCompletionMessage


class ChatCompletionResponse(BaseModel):
    model: str | None = None
    choices: list[ChatCompletionChoice]

    model_config = ConfigDict(extra="ignore")