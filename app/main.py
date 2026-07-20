from app.chatbot import get_response, reset_conversation

def main():
    print("LangChain Chatbot Started!")
    print("Commands:")
    print("  exit  - Quit the chatbot")
    print("  reset - Clear conversation history\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "reset":
            reset_conversation()
            print("Conversation reset.\n")
            continue

        if not user_input:
            print("Please enter a message.\n")
            continue

        try:
            response = get_response(user_input)
            print(f"Bot: {response}\n")

        except Exception as error:
            print(f"An error occurred: {error}\n")


if __name__ == "__main__":
    main()