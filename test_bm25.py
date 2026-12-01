
from src.hybrid_search import bm25_search

chunks = [
    {
        "id": "chunk_1",
        "text": "Retrieval Augmented Generation combines retrieval and language generation.",
        "metadata": {"source": "GenAI.pdf", "page": 1}
    },
    {
        "id": "chunk_2",
        "text": "Embeddings convert text into numerical vector representations.",
        "metadata": {"source": "GenAI.pdf", "page": 2}
    },
    {
        "id": "chunk_3",
        "text": "Vector databases store embeddings and support similarity search.",
        "metadata": {"source": "GenAI.pdf", "page": 3}
    }
]

question = "Explain embeddings and vector databases"

results = bm25_search(question, chunks, top_k=3)

print("\nBM25 SEARCH RESULTS")

for rank, item in enumerate(results, start=1):
    print(f"\nRank: {rank}")
    print("ID:", item["id"])
    print("Document:", item["metadata"]["source"])
    print("Page:", item["metadata"]["page"])
    print("BM25 Score:", item["bm25_score"])
    print("Text:", item["text"])
