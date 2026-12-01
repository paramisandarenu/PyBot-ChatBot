
import re

from responses import RESPONSE_RULES, FALLBACK_RESPONSES
from responses import get_random_response


class Chatbot:
    """
    PyBot rule-based chatbot engine.

    Processes user messages, matches predefined conversation
    patterns, and generates suitable responses.
    """

    def __init__(self):
        self.name = "PyBot"

    def clean_message(self, message):
        """
        Normalize user input by removing unnecessary spaces
        and punctuation.
        """

        message = message.lower().strip()

        # Replace multiple spaces with a single space
        message = re.sub(r"\s+", " ", message)

        # Remove punctuation while preserving spaces
        message = re.sub(r"[^\w\s]", "", message)

        return message

    def get_response(self, user_message, previous_response=None):
        """
        Find a matching conversation pattern and return
        a suitable response.

        Avoid repeating the previous response when possible.
        """

        # Validate input
        if not isinstance(user_message, str):
            return "Please enter a valid text message."

        # Normalize message
        message = self.clean_message(user_message)

        # Handle empty input
        if not message:
            return "Please type something so we can chat!"

        # Check predefined conversation rules
        for rule in RESPONSE_RULES:

            for pattern in rule["patterns"]:

                if re.search(pattern, message, re.IGNORECASE):

                    available_responses = [
                        response
                        for response in rule["responses"]
                        if response != previous_response
                    ]

                    if available_responses:
                        return get_random_response(available_responses)

                    return get_random_response(rule["responses"])

        # Fallback responses
        available_responses = [
            response
            for response in FALLBACK_RESPONSES
            if response != previous_response
        ]

        if available_responses:
            return get_random_response(available_responses)

        return get_random_response(FALLBACK_RESPONSES)
    
# ==========================================
# SIMPLE CONSOLE TESTING
# ==========================================

if __name__ == "__main__":

    bot = Chatbot()

    print("=" * 45)
    print("             Welcome to PyBot!")
    print("       Your Friendly Python Chatbot")
    print("       Type 'exit' to quit.")
    print("=" * 45)

    while True:

        user_input = input("\nYou: ")

        if user_input.strip().lower() == "exit":
            print("PyBot: Goodbye! Have a nice day!")
            break

        response = bot.get_response(user_input)

        print("PyBot:", response)
