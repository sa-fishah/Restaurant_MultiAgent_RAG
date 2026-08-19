import ollama


MODEL_NAME = "llama3.1:8b"


def ask_llm(system_prompt, user_prompt):

    response = ollama.chat(

        model=MODEL_NAME,

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": user_prompt
            }

        ]

    )

    return response["message"]["content"]