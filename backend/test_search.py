
from search import search_documents

query = input("Ask a question about your documents: ")

results = search_documents(query)

print("\nRelevant document passages:\n")

for result in results:
    print("=" * 60)

    print("Document ID:", result["document_id"])
    print("Similarity:", round(result["similarity"], 4))
    print("Content:", result["text"])
