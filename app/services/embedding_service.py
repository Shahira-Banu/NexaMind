
from sentence_transformers import SentenceTransformer

# Load the embedding model once and reuse it.
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text: str) -> list[float]:
    return model.encode(text).tolist()


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    return model.encode(texts).tolist()
