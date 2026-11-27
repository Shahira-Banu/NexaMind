
import chromadb

from app.services.embedding_service import (
    generate_embedding,
    generate_embeddings
)

# Initialize persistent ChromaDB storage
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="nexamind_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(document_id: int, chunks: list[dict]):
    """Generate embeddings and store document chunks in ChromaDB."""

    if not chunks:
        return

    texts = [chunk["content"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    ids = [
        f"doc_{document_id}_chunk_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": document_id,
            "chunk_index": index,
            "page_number": chunk["page_number"]
        }
        for index, chunk in enumerate(chunks)
    ]

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search_chunks(
    question: str,
    document_id: int | None = None,
    top_k: int = 5
):
    """Find the most relevant document chunks for a question."""

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    if collection.count() == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    query_embedding = generate_embedding(question)

    # Restrict the search to one document when an ID is supplied
    filters = (
        {"document_id": document_id}
        if document_id is not None
        else None
    )

    # Count matching chunks before requesting search results
    if filters:
        matching_records = collection.get(
            where=filters,
            include=["metadatas"]
        )
        matching_count = len(matching_records["ids"])
    else:
        matching_count = collection.count()

    if matching_count == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    query_arguments = {
        "query_embeddings": [query_embedding],
        "n_results": min(top_k, matching_count)
    }

    if filters:
        query_arguments["where"] = filters

    results = collection.query(**query_arguments)

    return results
