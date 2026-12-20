
from ai_features import summarize_document, generate_faq

document_id = int(input("Enter document ID: "))

print("\nGenerating summary...\n")

summary = summarize_document(document_id)

print(summary)

print("\nGenerating FAQs...\n")

faqs = generate_faq(document_id)

print(faqs)

