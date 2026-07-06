# ==========================================
#        SIMPLE RULE-BASED CHATBOT
# ==========================================

def show_menu():
    print("\nI can respond to the following:")
    print("• hello")
    print("• hi")
    print("• how are you")
    print("• what is your name")
    print("• what can you do")
    print("• who created you")
    print("• thank you")
    print("• bye")


def get_response(user_input):
    user_input = user_input.strip().lower()

    if user_input == "hello":
        return "Hello! Welcome. How can I help you today?"

    elif user_input == "hi":
        return "Hi! Nice to meet you."

    elif user_input == "how are you":
        return "I'm doing great. Thanks for asking!"

    elif user_input == "what is your name":
        return "My name is PythonBot."

    elif user_input == "what can you do":
        return "I can answer simple predefined questions."

    elif user_input == "who created you":
        return "I was created using Python as a rule-based chatbot project."

    elif user_input == "thank you":
        return "You're welcome! Happy to help."

    elif user_input == "bye":
        return "Goodbye! Have a wonderful day."

    else:
        return "Sorry, I don't understand that. Please try one of the listed commands."


def chatbot():
    print("=" * 50)
    print("         SIMPLE RULE-BASED CHATBOT")
    print("=" * 50)
    print("Type 'bye' anytime to exit the chatbot.")

    show_menu()

    while True:
        user = input("\nYou : ")

        response = get_response(user)
        print("Bot :", response)

        if user.strip().lower() == "bye":
            print("\nChatbot closed successfully.")
            break


# Run the chatbot
chatbot()