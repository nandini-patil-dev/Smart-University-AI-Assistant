
from src.text_chunker import split_text

sample_text = """
UNIT IV - RETRIEVAL AUGMENTED GENERATION

Retrieval Augmented Generation is a technique
that combines information retrieval with
large language models.

It helps AI systems retrieve relevant
information from external documents.

The retrieved information is then used
to generate accurate and context-aware answers.
"""

chunks = split_text(
    sample_text,
    chunk_size=100,
    overlap=20
)

print("\nTOTAL CHUNKS:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {index}")
    print("-" * 40)
    print(chunk)
