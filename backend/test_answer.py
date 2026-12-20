
from answer import answer_question

question = input("Ask a question about your documents: ")

result = answer_question(question)

print("\nAI Answer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print("- Document ID:", source["document_id"])
    print("  Chunk ID:", source["chunk_id"])
    print("  Similarity:", source["similarity"])
    print("  Content:", source["text"])
