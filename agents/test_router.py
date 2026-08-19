from agents.router_agent import classify_query


questions = [
    "Where is the restaurant located?",        
    "What desserts do you have?",
    "My burger was cold.",
    "I received the wrong order.",
    "What are your opening hours?"
]


for question in questions:

    print("=" * 60)
    print("Question:", question)

    category = classify_query(question)

    print("Category:", category)