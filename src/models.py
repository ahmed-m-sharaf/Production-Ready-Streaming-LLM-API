from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message:str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="message to be sent to the model"
        )
    
    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2
    )
    

class ChatResponse(BaseModel):
    answer: str
    model: str
    cached: bool = False