from agents.prompts import ROUTER_PROMPT
from llm.ollama_client import ask_llm


def classify_query(question):

    response = ask_llm(

        system_prompt=ROUTER_PROMPT,

        user_prompt=question

    )

    return response.strip().upper()