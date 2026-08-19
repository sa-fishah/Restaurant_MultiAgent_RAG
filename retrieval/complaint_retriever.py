# retrieval/retriever.py
from retrieval.similarity import cosine_similarity
from retrieval.reranker import rerank
from retrieval.complaint_loader import embedding_model, documents


# ======================================
# PATH CONFIGURATION
# ======================================



# ======================================
# LOAD EMBEDDINGS
# ======================================



# ======================================
# RETRIEVE DOCUMENTS
# ======================================
def retrieve(
    query,
    top_k=5
):

    
    # Convert query into embedding
    query_embedding = embedding_model.encode(query)

    results = []

    # Calculate cosine similarity
    for doc in documents:

        score = cosine_similarity(
            query_embedding,
            doc["embedding"]
        )

        results.append(
            {
                "id": doc["id"],
                "text": doc["text"],
                "metadata": doc["metadata"],
                "score": score
            }
        )

    # Sort by cosine similarity
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:top_k]


   