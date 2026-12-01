

import re

from rank_bm25 import BM25Okapi

from src.vector_store import collection, search_chunks


def tokenize(text):
    """Convert text into lowercase word tokens."""
    return re.findall(r"\b\w+\b", text.lower())


def bm25_search(question, top_k=4):
    """Retrieve relevant chunks using BM25 keyword search."""

    data = collection.get(
        include=["documents", "metadatas"]
    )

    documents = data.get("documents") or []
    metadatas = data.get("metadatas") or []
    ids = data.get("ids") or []

    if not documents:
        return []

    tokenized_corpus = [
        tokenize(document) for document in documents
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    tokenized_question = tokenize(question)

    scores = bm25.get_scores(tokenized_question)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices:

        if scores[index] <= 0:
            continue

        results.append({
            "id": ids[index],
            "text": documents[index],
            "metadata": metadatas[index],
            "bm25_score": float(scores[index])
        })

        if len(results) >= top_k:
            break

    return results


def reciprocal_rank_fusion(
    vector_results,
    keyword_results,
    k=60,
    top_k=4
):
    """Combine vector and BM25 rankings using RRF."""

    scores = {}
    documents = {}

    # Add vector search rankings.
    for rank, item in enumerate(vector_results, start=1):

        chunk_id = item["id"]

        scores[chunk_id] = scores.get(chunk_id, 0) + (
            1 / (k + rank)
        )

        documents[chunk_id] = item

    # Add BM25 search rankings.
    for rank, item in enumerate(keyword_results, start=1):

        chunk_id = item["id"]

        scores[chunk_id] = scores.get(chunk_id, 0) + (
            1 / (k + rank)
        )

        if chunk_id not in documents:
            documents[chunk_id] = item

    ranked_ids = sorted(
        scores,
        key=lambda chunk_id: scores[chunk_id],
        reverse=True
    )

    final_results = []

    for chunk_id in ranked_ids[:top_k]:

        item = documents[chunk_id].copy()

        item["rrf_score"] = scores[chunk_id]

        final_results.append(item)

    return final_results


def hybrid_search(question, top_k=4):
    """Perform vector search + BM25 + RRF."""

    vector_results = search_chunks(
        question,
        top_k=top_k
    )

    keyword_results = bm25_search(
        question,
        top_k=top_k
    )

    final_results = reciprocal_rank_fusion(
        vector_results,
        keyword_results,
        k=60,
        top_k=top_k
    )

    return final_results
