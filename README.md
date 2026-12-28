# Rule-Based Python Chatbot

A simple, beginner-friendly rule-based chatbot written in Python using `if-elif-else` conditions, functions, loops, and standard input/output (`input()` and `print()`).

## Features

- Interactive command-line conversation loop
- Case-insensitive input handling with automatic trimming of extra spaces and trailing punctuation (`?`, `!`, `.`)
- Predefined responses for common greetings and phrases
- Graceful handling of empty inputs and keyboard interrupts (`Ctrl+C` / EOF)

## Requirements

- Python 3.x (no external libraries required)

## Getting Started

1. Open a terminal in the project folder.
2. Run the chatbot script:

```bash
python chatbot.py
```

## Supported Inputs

| User Input | Chatbot Reply |
| --- | --- |
| `hello`, `hi`, `hey` | `Hi!` |
| `how are you`, `how r u`, `how are you doing` | `I'm fine, thanks!` |
| `what is your name`, `who are you`, `your name` | `I'm a simple rule-based Python chatbot.` |
| `thanks`, `thank you` | `You're welcome!` |
| `help` | `Try saying 'hello', 'how are you', 'what is your name', 'thanks', or 'bye' to exit.` |
| `bye`, `goodbye`, `exit`, `quit` | `Goodbye!` (ends the chat) |
| Any other text | `Sorry, I don't understand that yet. Type 'help' to see what I can reply to.` |

## Example Conversation

```text
Chatbot: Hello! I am a simple rule-based chatbot. Type 'bye' to exit.
You: Hello!
Chatbot: Hi!
You: How are you?
Chatbot: I'm fine, thanks!
You: bye
Chatbot: Goodbye!
```

## Project Structure

- `chatbot.py` — Main chatbot implementation (`normalize_input`, `get_response`, `is_exit_message`, and `run_chatbot`)
- `README.md` — Project documentation
