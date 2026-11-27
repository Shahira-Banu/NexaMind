
from pypdf import PdfReader


def extract_pdf_pages(file_path: str) -> list[dict]:
    reader = PdfReader(file_path)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages


def split_text(text: str, chunk_size: int = 180, overlap: int = 30):
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end == len(words):
            break

        start = end - overlap

    return chunks


def create_page_chunks(pages: list[dict]) -> list[dict]:
    result = []

    for page in pages:
        for index, content in enumerate(split_text(page["text"])):
            result.append({
                "page_number": page["page_number"],
                "content": content
            })

    return result
