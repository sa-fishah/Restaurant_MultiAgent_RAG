from ollama_client import generate_response

response = generate_response(
    "What is Artificial Intelligence?"
)

print("=" * 60)
print("LLM RESPONSE")
print("=" * 60)
print(response)