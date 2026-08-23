from pydantic import BaseModel, Field
class OptimizationRequest(BaseModel):
    execute: bool=False
class ChatRequest(BaseModel):
    message: str
class CloudAccount(BaseModel):
    provider: str
    name: str
    region: str='global'
    demo: bool=True
