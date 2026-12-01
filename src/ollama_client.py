
import requests


OLLAMA_URL = "http://localhost:11434"

LLM_MODEL = "llama3.2"

EMBEDDING_MODEL = "nomic-embed-text"


def generate_embeddings(texts):

    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": texts
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result["embeddings"]


def generate_answer(prompt):

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
