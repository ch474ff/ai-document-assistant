
from answer import llm
from database import SessionLocal
from models import Document


def get_document(document_id):
    db = SessionLocal()

    try:
        document = db.query(Document).filter(
            Document.id == document_id
        ).first()

        if not document:
            return None

        return {
            "filename": document.filename,
            "content": document.content
        }

    finally:
        db.close()


def summarize_document(document_id):
    document = get_document(document_id)

    if not document:
        return "Document not found."

    prompt = f"""
Summarize the following document.

Give:
1. A short overview
2. The main points
3. Important facts or conclusions

Use only the information in the document.

Document:
{document['content']}
"""

    response = llm.invoke(prompt)

    return response.content


def generate_faq(document_id):
    document = get_document(document_id)

    if not document:
        return "Document not found."

    prompt = f"""
Generate 5 useful FAQs based on the following document.

For each FAQ:
- Write a clear question
- Give a concise answer based only on the document

Format the output as:

Q1: Question
A1: Answer

Document:
{document['content']}
"""

    response = llm.invoke(prompt)

    return response.content
