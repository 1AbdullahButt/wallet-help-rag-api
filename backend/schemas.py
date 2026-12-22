"""Pydantic models: the shape of the data that goes in and out of our API.

FastAPI reads these to validate requests and to build the /docs page.
"""
from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500, examples=["How long does a card dispute take?"])
    top_k: int = Field(3, ge=1, le=10, description="How many chunks to retrieve")


class Source(BaseModel):
    title: str
    text: str
    score: float


class AskResponse(BaseModel):
    question: str
    answer: str
    sources: list[Source]


class AddDocumentRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, examples=["branch-hours"])
    text: str = Field(..., min_length=20, examples=["The TitliPay help desk in Islamabad is open from 10 am to 6 pm..."])


class AddDocumentResponse(BaseModel):
    title: str
    chunks_added: int
    total_chunks: int


class DocumentInfo(BaseModel):
    title: str
    chunks: int
