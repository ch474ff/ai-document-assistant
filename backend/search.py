
import numpy as np

from database import SessionLocal
from models import DocumentChunk
from embedding import generate_embedding


def search_documents(query, top_k=3):
    query_embedding = np.array(generate_embedding(query))

    db = SessionLocal()

    try:
        chunks = db.query(DocumentChunk).all()

        results = []

        for chunk in chunks:
            stored_embedding = np.array(chunk.embedding)

            similarity = np.dot(
                query_embedding,
                stored_embedding
            ) / (
                np.linalg.norm(query_embedding)
                * np.linalg.norm(stored_embedding)
            )

            results.append({
                "chunk_id": chunk.id,
                "document_id": chunk.document_id,
                "text": chunk.chunk_text,
                "similarity": float(similarity)
            })

        results.sort(
            key=lambda x: x["similarity"],
            reverse=True
        )

        return results[:top_k]

    finally:
        db.close()
