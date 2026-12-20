
from langchain_groq import ChatGroq

from search import search_documents


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


def answer_question(question):
    results = search_documents(question)

    if not results:
        return {
            "answer": "No documents have been uploaded yet.",
            "sources": []
        }

    context = ""

    for result in results:
        context += (
            f"\nDocument ID: {result['document_id']}\n"
            f"Content: {result['text']}\n"
        )

    prompt = f"""
You are an AI Document Assistant.

Answer the user's question using ONLY the provided document context.

Rules:
- Do not invent facts.
- If the context does not contain the answer, say
  "I could not find the answer in the uploaded documents."
- Give a clear and concise answer.

Document Context:
{context}

User Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    sources = [
        {
            "document_id": result["document_id"],
            "chunk_id": result["chunk_id"],
            "similarity": round(result["similarity"], 4),
            "text": result["text"]
        }
        for result in results
    ]

    return {
        "answer": response.content,
        "sources": sources
    }
