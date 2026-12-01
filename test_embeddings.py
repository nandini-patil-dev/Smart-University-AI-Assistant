from src.ollama_client import generate_embeddings

texts = [
    "What is artificial intelligence?",
    "Explain machine learning."
]

vectors = generate_embeddings(texts)

print("Number of vectors:", len(vectors))

print("Dimensions:", len(vectors[0]))

print("First vector:", vectors[0][:5])