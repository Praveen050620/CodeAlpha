def clean_message(user_message):
    """Remove extra spaces and convert the message to lowercase."""
    return user_message.strip().lower()


def print_welcome():
    """Display the welcome banner and instructions for the user."""
    print("========================================")
    print("   Welcome to the Rule-Based Chatbot!   ")
    print("========================================")
    print("Chatbot: Hello! Type 'help' to see what I understand, or 'bye' to exit.")
    print()


def get_help_text():
    """Return a list of messages the chatbot knows how to answer."""
    return (
        "Here are some things you can say to me:\n"
        "  - hello / hi / hey\n"
        "  - how are you\n"
        "  - what is your name\n"
        "  - what can you do\n"
        "  - good morning / good evening\n"
        "  - tell me a joke\n"
        "  - thank you / thanks\n"
        "  - help\n"
        "  - bye"
    )


def get_reply(user_message):
    """Return a predefined reply based on the user's message."""
    cleaned = clean_message(user_message)

    if cleaned == "":
        return "You didn't type anything! Please enter a message."
    elif cleaned == "hello":
        return "Hi!"
    elif cleaned == "hi" or cleaned == "hey":
        return "Hello there!"
    elif cleaned == "how are you":
        return "I'm fine, thanks!"
    elif cleaned == "what is your name" or cleaned == "who are you":
        return "I am a simple rule-based Python chatbot."
    elif cleaned == "what can you do":
        return "I can chat with you using predefined rules. Type 'help' to see my commands."
    elif cleaned == "good morning":
        return "Good morning! Hope you have a great day!"
    elif cleaned == "good afternoon":
        return "Good afternoon! How is your day going?"
    elif cleaned == "good evening":
        return "Good evening! Nice to talk to you."
    elif cleaned == "good night":
        return "Good night! Sleep well!"
    elif cleaned == "tell me a joke" or cleaned == "joke":
        return "Why do programmers prefer dark mode? Because light attracts bugs!"
    elif cleaned == "thank you" or cleaned == "thanks":
        return "You're welcome!"
    elif cleaned == "help":
        return get_help_text()
    elif cleaned == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can answer."


def is_unknown_reply(reply):
    """Check whether the chatbot returned the default fallback reply."""
    return reply.startswith("Sorry, I don't understand that.")


def print_summary(total_messages, unknown_messages):
    """Display a short summary of the chat session before exiting."""
    understood_messages = total_messages - unknown_messages
    print()
    print("----------------------------------------")
    print("Chat Summary:")
    print("  Total messages sent :", total_messages)
    print("  Understood messages :", understood_messages)
    print("  Unknown messages    :", unknown_messages)
    print("----------------------------------------")


def run_chatbot():
    """Run the main chatbot loop until the user types 'bye'."""
    print_welcome()

    total_messages = 0
    unknown_messages = 0

    while True:
        user_input = input("You: ")
        cleaned = clean_message(user_input)
        reply = get_reply(user_input)

        total_messages = total_messages + 1
        if is_unknown_reply(reply):
            unknown_messages = unknown_messages + 1

        print("Chatbot:", reply)

        if cleaned == "bye":
            break

    print_summary(total_messages, unknown_messages)


if __name__ == "__main__":
    run_chatbot()