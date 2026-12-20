
from embedding import generate_embedding

text = "Students must maintain 75 attendance."

embedding = generate_embedding(text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 10 values:", embedding[:10])
