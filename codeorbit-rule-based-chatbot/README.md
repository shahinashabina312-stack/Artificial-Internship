# CodeOrbit Tech AI Internship — Task 1: Rule-Based Chatbot

A simple, beginner-friendly **Rule-Based Chatbot** written in Python using `if` / `elif` / `else` statements and keyword matching. This project requires **no paid APIs, external AI APIs, or third-party packages**—it runs completely offline using Python's built-in standard library.

---

## Features

- **Greetings:** Responds warmly to `"hello"`, `"hi"`, `"hey"`, `"greetings"`, `"good morning"`, `"good afternoon"`, and `"good evening"`.
- **Simple Questions:** Answers common conversational questions such as:
  - `"How are you?"`
  - `"What is your name?"` / `"Who are you?"`
  - `"What can you do?"` / `"help"`
- **Gratitude & Farewell:** Handles `"thanks"` / `"thank you"` and exits cleanly on `"bye"`, `"goodbye"`, `"exit"`, `"quit"`, or `"see you"`.
- **Helpful Fallback:** Guides the user with supported example prompts whenever an unknown question is entered.
- **Beginner-Friendly Code:** Includes clear docstrings and inline comments explaining how every rule works.

---

## Requirements

- **Python 3.7 or higher** (uses only the built-in `string` module)
- No external libraries or API keys needed

---

## Project Structure

```text
codeorbit-rule-based-chatbot/
├── chatbot.py   # Main Python script containing the rule-based chatbot logic
└── README.md    # Project documentation, usage guide, and sample outputs
```

---

## How It Works

1. **Input Normalization (`normalize_input`)**
   - Converts the user's message to lowercase and trims leading/trailing whitespace.
   - Replaces punctuation marks (such as `?`, `!`, `.`, `,`) with spaces so `"Hello!"` and `"hello"` match the same rule.
   - Splits the text into a list of individual words (`words`) and joins them cleanly (`normalized_text`) for phrase matching.
2. **Rule Matching (`get_bot_response`)**
   - Checks the cleaned input through an ordered `if` / `elif` / `else` decision chain:
     1. Empty input check
     2. Goodbye / exit keywords (`bye`, `goodbye`, `exit`, `quit`, `see you`)
     3. Greeting keywords (`hello`, `hi`, `hey`, `good morning`, etc.)
     4. `"how are you"` variations
     5. `"what is your name"` / `"who are you"`
     6. `"what can you do"` / `"help"`
     7. Gratitude (`thanks`, `thank you`)
     8. Helpful fallback message when no rule matches
3. **Interactive Chat Loop (`main`)**
   - Continuously prompts the user for input (`You: `), prints the bot's reply (`OrbitBot: `), and stops cleanly when a goodbye keyword is detected or when `Ctrl+C` is pressed.

---

## How to Run

1. Open a terminal or command prompt.
2. Navigate to the project folder:
   ```bash
   cd codeorbit-rule-based-chatbot
   ```
3. Run the Python script:
   ```bash
   python chatbot.py
   ```
   *(On some systems, use `python3 chatbot.py` or `py chatbot.py`.)*

---

## Sample Inputs and Outputs

```text
=======================================================
   CodeOrbit Tech AI Internship - Rule-Based Chatbot   
=======================================================
Type 'help' to see what I can do, or 'bye' to exit.

You: hello
OrbitBot: Hello! Welcome to OrbitBot. How can I help you today?

You: how are you?
OrbitBot: I'm doing great, thank you for asking! I'm ready to chat. How are you doing?

You: what is your name?
OrbitBot: My name is OrbitBot! I am a simple rule-based chatbot built with Python for CodeOrbit Tech AI Internship Task 1.

You: what can you do?
OrbitBot: I am a rule-based chatbot using Python if/elif keyword matching. You can ask me:
  - Greetings (e.g., 'hello', 'hi', 'good morning')
  - 'How are you?'
  - 'What is your name?'
  - 'What can you do?'
  - Express thanks (e.g., 'thanks', 'thank you')
  - End the chat (e.g., 'bye', 'goodbye', 'exit')

You: what is the weather today?
OrbitBot: I'm sorry, I didn't understand that yet because I only follow simple keyword rules. Try saying 'hello', asking 'how are you?', 'what is your name?', 'what can you do?', or type 'bye' to exit.

You: thanks!
OrbitBot: You're very welcome! Let me know if there is anything else I can help with.

You: bye
OrbitBot: Goodbye! Thanks for chatting with me. Best of luck with your CodeOrbit Tech AI Internship!
```
