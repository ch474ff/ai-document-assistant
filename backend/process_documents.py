
from database import SessionLocal
from models import Document, DocumentChunk
from chunker import split_text
from embedding import generate_embedding

db = SessionLocal()

try:
    documents = db.query(Document).all()

    for document in documents:

        existing_chunks = db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document.id
        ).count()

        if existing_chunks > 0:
            print(f"Skipping {document.filename}, already processed")
            continue

        chunks = split_text(document.content or "")

        for index, chunk in enumerate(chunks):

            embedding = generate_embedding(chunk)

            db_chunk = DocumentChunk(
                document_id=document.id,
                chunk_text=chunk,
                embedding=embedding,
                chunk_index=index
            )

            db.add(db_chunk)

        db.commit()

        print(f"Processed {document.filename}")
        print(f"Created {len(chunks)} chunks")

finally:
    db.close()
