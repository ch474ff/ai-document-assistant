
from chatbot import chat

thread_id = "test-conversation-1"

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    result = chat(question, thread_id)

    print("\nAssistant:", result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(
            f"Document {source['document_id']}, "
            f"Chunk {source['chunk_id']}"
        )
