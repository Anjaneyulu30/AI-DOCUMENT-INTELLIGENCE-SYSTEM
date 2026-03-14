from pydantic import BaseModel


class PDFQuestionRequest(BaseModel):
    question: str


class ContentQuestionRequest(BaseModel):
    question: str
    content: str