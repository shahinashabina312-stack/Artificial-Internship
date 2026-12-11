"""
CodeOrbit Tech AI Internship - Task 1: Rule-Based Chatbot
A simple, beginner-friendly rule-based chatbot built using Python
if/elif statements and keyword matching (no external or paid AI APIs).
"""

import string


def normalize_input(user_input):
    """
    Clean the user's text so keyword matching works reliably.

    Returns:
        tuple: (normalized_text, word_list)
            - normalized_text (str): lowercase text with punctuation removed
            - word_list (list[str]): list of individual words
    """
    # Convert text to lowercase and remove extra spaces at the start and end.
    cleaned = user_input.lower().strip()

    # Replace punctuation marks (like ?, !, .) with spaces so words match cleanly.
    for mark in string.punctuation:
        cleaned = cleaned.replace(mark, " ")

    # Split into individual words and rebuild a cleanly spaced sentence.
    words = cleaned.split()
    normalized_text = " ".join(words)
    return normalized_text, words


def get_bot_response(user_input):
    """
    Decide what the chatbot should reply using if/elif keyword matching rules.

    Args:
        user_input (str): The raw message typed by the user.

    Returns:
        tuple: (response, should_exit)
            - response (str): The chatbot's reply message
            - should_exit (bool): True if the conversation should end, else False
    """
    normalized_text, words = normalize_input(user_input)

    # Rule 1: Handle empty input when the user just presses Enter.
    if not normalized_text:
        return (
            "It looks like you didn't type anything. Say 'hello' or type 'help' to begin!",
            False,
        )

    # Rule 2: Handle goodbye keywords first so the user can always exit cleanly.
    elif (
        "bye" in words
        or "goodbye" in words
        or "exit" in words
        or "quit" in words
        or "see you" in normalized_text
    ):
        return (
            "Goodbye! Thanks for chatting with me. Best of luck with your CodeOrbit Tech AI Internship!",
            True,
        )

    # Rule 3: Handle greetings by checking for common greeting words or phrases.
    elif (
        "hello" in words
        or "hi" in words
        or "hey" in words
        or "greetings" in words
        or "good morning" in normalized_text
        or "good afternoon" in normalized_text
        or "good evening" in normalized_text
    ):
        return (
            "Hello! Welcome to OrbitBot. How can I help you today?",
            False,
        )

    # Rule 4: Answer "how are you?" variations by matching the phrase in normalized text.
    elif (
        "how are you" in normalized_text
        or "how are u" in normalized_text
        or "how r u" in normalized_text
    ):
        return (
            "I'm doing great, thank you for asking! I'm ready to chat. How are you doing?",
            False,
        )

    # Rule 5: Answer "what is your name?" or "who are you?" questions.
    elif (
        "what is your name" in normalized_text
        or "your name" in normalized_text
        or "who are you" in normalized_text
    ):
        return (
            "My name is OrbitBot! I am a simple rule-based chatbot built with Python for CodeOrbit Tech AI Internship Task 1.",
            False,
        )

    # Rule 6: Answer "what can you do?" or "help" by listing supported topics.
    elif (
        "what can you do" in normalized_text
        or "help" in words
        or "features" in words
    ):
        return (
            "I am a rule-based chatbot using Python if/elif keyword matching. "
            "You can ask me:\n"
            "  - Greetings (e.g., 'hello', 'hi', 'good morning')\n"
            "  - 'How are you?'\n"
            "  - 'What is your name?'\n"
            "  - 'What can you do?'\n"
            "  - Express thanks (e.g., 'thanks', 'thank you')\n"
            "  - End the chat (e.g., 'bye', 'goodbye', 'exit')",
            False,
        )

    # Rule 7: Handle expressions of gratitude such as "thanks" or "thank you".
    elif (
        "thanks" in words
        or "thank" in words
        or "thank you" in normalized_text
    ):
        return (
            "You're very welcome! Let me know if there is anything else I can help with.",
            False,
        )

    # Rule 8 (Fallback): Give a helpful response when no rule matches the input.
    else:
        return (
            "I'm sorry, I didn't understand that yet because I only follow simple keyword rules. "
            "Try saying 'hello', asking 'how are you?', 'what is your name?', 'what can you do?', "
            "or type 'bye' to exit.",
            False,
        )


def main():
    """Run the interactive command-line chat loop."""
    print("=" * 55)
    print("   CodeOrbit Tech AI Internship - Rule-Based Chatbot   ")
    print("=" * 55)
    print("Type 'help' to see what I can do, or 'bye' to exit.\n")

    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            # Handle Ctrl+C or unexpected end-of-input gracefully.
            print("\nOrbitBot: Goodbye! Thanks for chatting.")
            break

        response, should_exit = get_bot_response(user_input)
        print(f"OrbitBot: {response}\n")

        if should_exit:
            break


if __name__ == "__main__":
    main()
