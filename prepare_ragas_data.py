
import json
from src.rag_pipeline import ask_question

test_questions = [
    {
        "question": "What is Generative AI?",
        "ground_truth": "Generative AI is artificial intelligence that creates new content such as text, images and other forms of data."
    },
    {
        "question": "What are embeddings?",
        "ground_truth": "Embeddings are numerical vector representations of text that capture semantic meaning."
    },
    {
        "question": "What is Retrieval-Augmented Generation?",
        "ground_truth": "RAG combines information retrieval with language generation to produce answers grounded in retrieved external information."
    },
    {
        "question": "What is BM25?",
        "ground_truth": "BM25 is a keyword-based information retrieval algorithm used to rank documents according to their relevance."
    },
    {
        "question": "What is hybrid search?",
        "ground_truth": "Hybrid search combines keyword-based retrieval and semantic vector search."
    },
    {
        "question": "What is Reciprocal Rank Fusion?",
        "ground_truth": "RRF combines ranked search results using reciprocal rank scores."
    },
    {
        "question": "What is faithfulness in RAG evaluation?",
        "ground_truth": "Faithfulness measures whether the generated answer is supported by the retrieved context."
    }
]

evaluation_data = []

for item in test_questions:
    print("Processing:", item["question"])

    response = ask_question(item["question"])

    evaluation_data.append({
        "question": item["question"],
        "answer": response["answer"],
        "contexts": response["contexts"],
        "ground_truth": item["ground_truth"]
    })

with open("ragas_dataset.json", "w", encoding="utf-8") as file:
    json.dump(
        evaluation_data,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nEvaluation dataset created successfully!")
print("Total questions:", len(evaluation_data))
