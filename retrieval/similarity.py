# retrieval/similarity.py

import numpy as np


def cosine_similarity(vector_a, vector_b):
    """
    Calculate cosine similarity between two vectors.

    Formula:
    
        A . B
    -------------
    ||A|| ||B||

    Returns:
        similarity score between -1 and 1
    """

    vector_a = np.array(vector_a)
    vector_b = np.array(vector_b)


    dot_product = np.dot(
        vector_a,
        vector_b
    )


    norm_a = np.linalg.norm(
        vector_a
    )

    norm_b = np.linalg.norm(
        vector_b
    )


    if norm_a == 0 or norm_b == 0:
        return 0.0


    similarity = (
        dot_product /
        (norm_a * norm_b)
    )


    return float(similarity)