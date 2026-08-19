from retrieval.complaint_retriever import retrieve
from retrieval.reranker import rerank


def search(
    query,
    top_k=10,
    final_k=3
):
    """
    Complete retrieval pipeline.

    Step 1 : Cosine Similarity Retrieval
    Step 2 : CrossEncoder Re-ranking
    Step 3 : Return Best Results
    """

    candidates = retrieve(
        query=query,
        top_k=top_k
    )

    reranked = rerank(
        query=query,
        candidates=candidates,
        top_k=final_k
    )

    return reranked