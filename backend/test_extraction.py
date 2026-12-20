
from document_processor import extract_text

file_path = "uploads/Sanganitra Project Proposal.pdf"

text = extract_text(file_path, "Sanganitra Project Proposal.pdf")

print(text)
