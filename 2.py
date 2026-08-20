def get_response(user_input):
    """Takes user input and returns a reply."""
    user_input = user_input.lower().strip()  # normalize input

    if user_input == "hello" or user_input == "hi":
        return "Hi! How can I help you today?"
    elif user_input == "how are you":
        return "I'm fine, thanks! How about you?"
    elif user_input == "what is your name":
        return "I'm a sara."
    elif user_input == "bye" or user_input == "goodbye":
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def chatbot():
    """Main chatbot loop that keeps running until user says bye."""
    print("Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)

        if user_input.lower().strip() in ["bye", "goodbye"]:
            break


# Run the chatbot
if __name__ == "__main__":
    chatbot()