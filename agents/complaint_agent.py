from retrieval.complaint_pipeline import search
from retrieval.context_builder import build_context

from llm.ollama_client import ask_llm
from llm.prompts import COMPLAINT_SYSTEM_PROMPT


def handle_complaint(question, history):
    """
    Handle all complaint-related queries.
    """

    # ==========================================
    # Step 1: Retrieve Complaint Documents
    # ==========================================

    results = search(
        query=question,
        top_k=10,
        final_k=3
    )

    # ==========================================
    # Step 2: Build Complaint Context
    # ==========================================

    context = build_context(results)

    # ==========================================
    # Step 3: Build User Prompt
    # ==========================================

    user_prompt = f"""
Conversation History:

{history}

Complaint Policy:

{context}

Current Question:

{question}
"""

    # ==========================================
    # Step 4: Ask the LLM
    # ==========================================

    answer = ask_llm(
        system_prompt=COMPLAINT_SYSTEM_PROMPT,
        user_prompt=user_prompt
    )

    return answer