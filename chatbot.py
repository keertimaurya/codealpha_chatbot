"""A simple, beginner-friendly rule-based chatbot in Python."""

EXIT_COMMANDS = ("bye", "goodbye", "exit", "quit")


def normalize_input(text: str) -> str:
    """Clean user input by trimming spaces, lowercasing, and removing trailing punctuation."""
    return text.strip().lower().rstrip("?!. ")


def get_response(user_input: str) -> str:
    """Return a predefined reply based on rule-based if-elif conditions."""
    cleaned = normalize_input(user_input)

    if cleaned in ("hello", "hi", "hey"):
        return "Hi!"
    elif cleaned in ("how are you", "how r u", "how are you doing"):
        return "I'm fine, thanks!"
    elif cleaned in ("what is your name", "who are you", "your name"):
        return "I'm a simple rule-based Python chatbot."
    elif cleaned in ("thanks", "thank you"):
        return "You're welcome!"
    elif cleaned == "help":
        return "Try saying 'hello', 'how are you', 'what is your name', 'thanks', or 'bye' to exit."
    elif cleaned in EXIT_COMMANDS:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can reply to."


def is_exit_message(user_input: str) -> bool:
    """Check whether the user wants to end the conversation."""
    return normalize_input(user_input) in EXIT_COMMANDS


def run_chatbot() -> None:
    """Run the interactive chatbot loop using input/output statements."""
    print("Chatbot: Hello! I am a simple rule-based chatbot. Type 'bye' to exit.")

    while True:
        try:
            user_message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break

        if not user_message.strip():
            print("Chatbot: Please type something (or 'bye' to exit).")
            continue

        reply = get_response(user_message)
        print(f"Chatbot: {reply}")

        if is_exit_message(user_message):
            break


if __name__ == "__main__":
    run_chatbot()
