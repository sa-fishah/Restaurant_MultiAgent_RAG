from agents.router_agent import classify_query
from agents.general_menu_agent import handle_query
from agents.complaint_agent import handle_complaint
from memory.conversation_history import ConversationHistory



history = ConversationHistory()
            
def chatbot():

    print("=" * 60)
    print("Restaurant Multi-Agent Chatbot")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:

        question = input("\nYou: ")

        # Exit chatbot
        if question.lower() == "exit":
            break

        # Clear conversation history
        if question.lower() == "clear":
            history.clear()
            print("\nConversation history has been cleared.")
            continue

        history.add_user_message(question)

        # ==========================================
        # Step 1: Route the query
        # ==========================================

        category = classify_query(question)

        print(f"\n[Router] -> {category}")

        # ==========================================
        # Step 2: Call the appropriate agent
        # ==========================================

        if category == "GENERAL_MENU":

            answer = handle_query(
                question=question,
                history=history.get_history()
            )

        elif category == "COMPLAINT":

            answer = handle_complaint(
                question=question,
                history=history.get_history()
            )

        elif category == "IRRELEVANT":

            answer = (
                "I'm the virtual assistant for Urban Spice Kitchen.\n\n"
                "I can help you with:\n"
                "- Menu\n"
                "- Food & Drinks\n"
                "- Prices\n"
                "- Opening Hours\n"
                "- Reservations\n"
                "- Location\n"
                "- Contact Information\n"
                "- Customer Complaints\n\n"
                "Please ask me a restaurant-related question."
            )

        else:

            answer = (
                "Sorry, I couldn't determine the appropriate agent."
            )

        # ==========================================
        # Step 3: Display response
        # ==========================================

        print("\nAssistant:")
        print(answer)

        history.add_assistant_message(answer)


if __name__ == "__main__":
    chatbot()