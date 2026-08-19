from sentence_transformers import CrossEncoder

print("Loading CrossEncoder...")

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

print("CrossEncoder Loaded")
def rerank(query, candidates, top_k=3):
    """
    Rerank retrieved candidates using CrossEncoder.
    """

    pairs = []

    for doc in candidates:
        pairs.append(
            (
                query,
                doc["text"]
            )
        )

    scores = reranker.predict(pairs)

    for doc, score in zip(candidates, scores):
        doc["rerank_score"] = float(score)

    candidates.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return candidates[:top_k]