
from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException
)

from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import SessionLocal, Base, engine
from app.models.document import Document, DocumentChunk

from app.services.document_service import (
    extract_pdf_pages,
    create_page_chunks
)

from app.services.embedding_service import generate_embedding
from app.services.vector_service import (
    store_chunks,
    search_chunks
)

from app.services.llm_service import generate_answer


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

Base.metadata.create_all(bind=engine)


class QuestionRequest(BaseModel):
    question: str


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    file_path = None

    try:

        if not file.filename:
            raise HTTPException(
                status_code=400,
                detail="No file selected."
            )

        if Path(file.filename).suffix.lower() != ".pdf":
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported."
            )

        unique_filename = f"{uuid4()}.pdf"
        file_path = UPLOAD_DIR / unique_filename

        with file_path.open("wb") as buffer:

            while content := await file.read(1024 * 1024):
                buffer.write(content)

        pages = extract_pdf_pages(str(file_path))

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF."
            )

        chunks = create_page_chunks(pages)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No usable text chunks found."
            )

        document = Document(
            filename=file.filename,
            file_type="PDF"
        )

        db.add(document)
        db.flush()

        document_chunks = []

        for index, chunk in enumerate(chunks):

            embedding = generate_embedding(chunk["content"])

            document_chunks.append(
                DocumentChunk(
                    document_id=document.id,
                    chunk_index=index,
                    page_number=chunk["page_number"],
                    content=chunk["content"],
                    embedding=embedding
                )
            )

        db.add_all(document_chunks)
        db.commit()
        db.refresh(document)

        store_chunks(document.id, chunks)

        return {
            "message": "Document uploaded and processed successfully.",
            "document_id": document.id,
            "filename": document.filename,
            "total_pages": len(pages),
            "total_chunks": len(chunks)
        }

    except HTTPException:
        db.rollback()

        if file_path and file_path.exists():
            file_path.unlink()

        raise

    except Exception as error:
        db.rollback()

        if file_path and file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )


@router.post("/{document_id}/ask")
def ask_document(
    document_id: int,
    request: QuestionRequest,
    db: Session = Depends(get_db)
):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    results = search_chunks(
        question=question,
        document_id=document_id,
        top_k=5
    )

    retrieved_documents = results.get("documents") or [[]]
    retrieved_metadata = results.get("metadatas") or [[]]
    retrieved_distances = results.get("distances") or [[]]

    passages = retrieved_documents[0] if retrieved_documents else []
    metadata = retrieved_metadata[0] if retrieved_metadata else []
    distances = retrieved_distances[0] if retrieved_distances else []

    if not passages:
        return {
            "document_id": document_id,
            "filename": document.filename,
            "question": question,
            "answer": (
                "I could not find relevant passages in this document "
                "to answer your question."
            ),
            "sources": []
        }

    context_parts = []
    sources = []

    for index, passage in enumerate(passages):

        passage_metadata = (
            metadata[index]
            if index < len(metadata)
            else {}
        )

        page_number = passage_metadata.get("page_number")

        context_parts.append(
            f"[Document: {document.filename}; "
            f"Page: {page_number}]\n{passage}"
        )

        sources.append({
            "filename": document.filename,
            "page_number": page_number,
            "content": passage
        })

    context = "\n\n---\n\n".join(context_parts)

    answer = generate_answer(
        question=question,
        context=context
    )

    return {
        "document_id": document_id,
        "filename": document.filename,
        "question": question,
        "answer": answer,
        "sources": sources
    }
