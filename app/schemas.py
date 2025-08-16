from __future__ import annotations
from pydantic import BaseModel, Field
class IngestRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)
class SentimentResult(BaseModel):
    label: str
    score: float
