from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    user_id: str = "usuario_demo"
    message: str = Field(..., min_length=1)
    device_id: Optional[str] = None
    online: bool = True


class AvatarPayload(BaseModel):
    speak: bool = True
    provider: str = "mock"


class PacoResponse(BaseModel):
    priority: int
    intent: str
    text: str
    source: str
    action: Optional[Dict[str, Any]] = None
    avatar: AvatarPayload = AvatarPayload()
