
from document_processor import extract_text
from chunker import split_text

file_path = "uploads/Sanganitra Project Proposal.pdf"

text = extract_text(file_path, "Sanganitra Project Proposal.pdf")

chunks = split_text(text)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)
