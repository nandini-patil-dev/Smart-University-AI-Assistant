

import chromadb

from src.ollama_client import generate_embeddings


client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="university_documents",
    metadata={"hnsw:space": "cosine"}
)


def clear_vector_store():
    """Remove all previously indexed document chunks."""
    existing = collection.get()
    ids = existing.get("ids", [])

    if ids:
        collection.delete(ids=ids)

    return len(ids)


def store_chunks(chunks):
    """Store chunks with their original PDF source and page."""

    if not chunks:
        return 0

    texts = [item["text"] for item in chunks]
    embeddings = generate_embeddings(texts)

    ids = [item["id"] for item in chunks]

    metadatas = [
        {
            "source": item["source"],
            "page": int(item["page"]),
            "chunk": int(item["chunk"])
        }
        for item in chunks
    ]

    # Replace existing chunks from the same PDF.
    sources = set(item["source"] for item in chunks)

    for source in sources:
        collection.delete(where={"source": source})

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)


def search_chunks(question, top_k=4):

    if collection.count() == 0:
        return []

    query_embedding = generate_embeddings([question])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for i, text in enumerate(results["documents"][0]):

       retrieved.append({
    "id": results["ids"][0][i],
    "text": text,
    "metadata": results["metadatas"][0][i],
    "distance": results["distances"][0][i]
})

    return retrieved
