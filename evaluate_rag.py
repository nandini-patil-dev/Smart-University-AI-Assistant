
import pandas as pd
from datasets import Dataset

from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)

from langchain_ollama import ChatOllama, OllamaEmbeddings

from src.rag_pipeline import ask_question


# -----------------------------------
# 1. Configure Ollama evaluator models
# -----------------------------------

evaluator_llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

evaluator_embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# -----------------------------------
# 2. Create evaluation test questions
# -----------------------------------

test_questions = [
    {
        "question": "What is Generative AI?",
        "ground_truth": (
            "Generative AI is artificial intelligence "
            "that creates new content such as text, images "
            "and other forms of data."
        )
    },
    {
        "question": "What are embeddings?",
        "ground_truth": (
            "Embeddings are numerical vector representations "
            "of text that capture semantic meaning."
        )
    },
    {
        "question": "What is Retrieval-Augmented Generation?",
        "ground_truth": (
            "RAG combines information retrieval with "
            "language generation to produce answers grounded "
            "in retrieved external information."
        )
    },
    {
        "question": "What is BM25?",
        "ground_truth": (
            "BM25 is a keyword-based information retrieval "
            "algorithm used to rank documents according "
            "to their relevance to a search query."
        )
    },
    {
        "question": "What is hybrid search?",
        "ground_truth": (
            "Hybrid search combines keyword-based retrieval "
            "and semantic vector search."
        )
    },
    {
        "question": "What is Reciprocal Rank Fusion?",
        "ground_truth": (
            "Reciprocal Rank Fusion combines ranked search "
            "results using reciprocal rank scores."
        )
    },
    {
        "question": "What is faithfulness in RAG evaluation?",
        "ground_truth": (
            "Faithfulness measures whether the generated "
            "answer is supported by the retrieved context."
        )
    }
]


# -----------------------------------
# 3. Collect chatbot answers and contexts
# -----------------------------------

evaluation_data = []

print("\nStarting chatbot evaluation...\n")

for item in test_questions:

    question = item["question"]

    print(f"Evaluating: {question}")

    response = ask_question(question)

    answer = response["answer"]

    contexts = response["contexts"]

    if not contexts:
        print("Warning: No contexts retrieved for this question.")

    evaluation_data.append({
        "question": question,
        "answer": answer,
        "contexts": contexts,
        "ground_truth": item["ground_truth"]
    })


# -----------------------------------
# 4. Create RAGAS dataset
# -----------------------------------

dataset = Dataset.from_list(evaluation_data)

print("\nEvaluation dataset created successfully.")


# -----------------------------------
# 5. Define RAGAS metrics
# -----------------------------------

metrics = [
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
]


# -----------------------------------
# 6. Run RAGAS evaluation
# -----------------------------------

print("\nRunning RAGAS evaluation...\n")

result = evaluate(
    dataset=dataset,
    metrics=metrics,
    llm=evaluator_llm,
    embeddings=evaluator_embeddings
)


# -----------------------------------
# 7. Display and save results
# -----------------------------------

results_df = result.to_pandas()

results_df.to_csv(
    "ragas_results.csv",
    index=False
)

print("\nIndividual evaluation results:")
print(results_df)

print("\nAverage RAGAS scores:")

metric_names = [
    "faithfulness",
    "answer_relevancy",
    "context_precision",
    "context_recall"
]

for metric in metric_names:
    if metric in results_df.columns:
        score = results_df[metric].mean()
        print(f"{metric}: {score:.3f}")

print("\nEvaluation completed!")
print("Results saved to ragas_results.csv")
