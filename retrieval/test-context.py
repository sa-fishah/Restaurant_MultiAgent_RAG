from pipeline import search
from context_builder import build_context


query = "Where is the restaurant located?"

results = search(
    query=query,
    top_k=10,
    final_k=3
)

context = build_context(results)

print("=" * 60)
print("LLM CONTEXT")
print("=" * 60)

print(context)