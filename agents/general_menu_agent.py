from retrieval.pipeline import search
from retrieval.context_builder import build_context

from llm.ollama_client import ask_llm
from llm.prompts import GENERAL_SYSTEM_PROMPT


def handle_query(question, history):
    """
    Handle all General/Menu related questions.
    """

    # ==========================================
    # Step 1: Retrieve Relevant Documents
    # ==========================================

    results = search(
        query=question,
        top_k=10,
        final_k=3
    )

    # ==========================================
    # Step 2: Build Restaurant Context
    # ==========================================

    context = build_context(results)

    # ==========================================
    # Step 3: Build User Prompt
    # ==========================================

    user_prompt = f"""
Conversation History:

{history}

Restaurant Context:

{context}

Current Question:

{question}
"""

    # ==========================================
    # Step 4: Ask the LLM
    # ==========================================

    answer = ask_llm(
        system_prompt=GENERAL_SYSTEM_PROMPT,
        user_prompt=user_prompt
    )

    return answer