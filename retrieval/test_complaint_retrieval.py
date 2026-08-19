from retrieval.complaint_pipeline import search


test_queries = [
    "I received the wrong item.",
    "My order had a missing item.",
    "My food arrived cold."
]


for query in test_queries:

    print("\n" + "=" * 70)
    print("Query:", query)

    results = search(
        query=query,
        top_k=10,
        final_k=3
    )

    for result in results:

        print(f"\nID: {result['id']}")
        print(f"Metadata: {result['metadata']}")
        print(f"Text: {result['text']}")
        print(f"Cosine Score : {result['score']:.4f}")
        print(f"Rerank Score : {result['rerank_score']:.4f}")