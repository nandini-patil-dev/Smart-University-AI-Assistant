
from src.text_chunker import split_text

text = """
Retrieval Augmented Generation combines information
retrieval with language generation.

Embeddings convert text into numerical vectors.

Vector databases store and retrieve those vectors.
"""

chunks = split_text(text, chunk_size=80, overlap=20)

for i, chunk in enumerate(chunks):
    print("CHUNK:", i + 1)
    print(chunk)
    print("----------------")
