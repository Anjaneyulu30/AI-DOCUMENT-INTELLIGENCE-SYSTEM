from fastapi import APIRouter, UploadFile
from rag_service import RAGService
from pdf_service import PDFService
from code_service import CodeService
from request_schema import PDFQuestionRequest, ContentQuestionRequest

router = APIRouter()

rag = RAGService()
pdf_service = PDFService()
code_service = CodeService()


@router.post("/upload_pdf")
async def upload_pdf(file: UploadFile):

    text = pdf_service.extract_text(file)

    rag.index_text(text)

    return {"message": "PDF indexed successfully"}


@router.post("/ask_pdf")
async def ask_pdf(request: PDFQuestionRequest):

    answer = rag.answer_from_doc(request.question)

    return {"answer": answer}


@router.post("/ask_content")
async def ask_content(request: ContentQuestionRequest):

    answer = code_service.ask_question(
        request.content,
        request.question
    )

    return {"answer": answer}