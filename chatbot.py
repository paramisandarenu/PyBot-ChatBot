
import re

from responses import RESPONSE_RULES, FALLBACK_RESPONSES
from responses import get_random_response


class Chatbot:
    """
    PyBot rule-based chatbot engine.
    Processes user messages and generates responses.
    """

    def __init__(self):
        self.name = "PyBot"

    def clean_message(self, message):
        """Clean and normalize user input."""

        message = message.lower().strip()

        return message

    def get_response(self, user_message):
        """
        Find a matching pattern and return a suitable response.
        """

        if not isinstance(user_message, str):
            return "Please enter a valid text message."

        message = self.clean_message(user_message)

        if not message:
            return "Please type something so we can chat!"

        # Check each response rule
        for rule in RESPONSE_RULES:

            for pattern in rule["patterns"]:

                if re.search(pattern, message, re.IGNORECASE):

                    return get_random_response(rule["responses"])

        # Return fallback response if no rule matches
        return get_random_response(FALLBACK_RESPONSES)


# ==========================================
# SIMPLE TESTING
# ==========================================

if __name__ == "__main__":

    bot = Chatbot()

    print("=" * 40)
    print("       Welcome to PyBot!")
    print("       Type 'exit' to quit.")
    print("=" * 40)

    while True:

        user_input = input("\nYou: ")

        if user_input.lower().strip() == "exit":
            print("PyBot: Goodbye! Have a nice day!")
            break

        response = bot.get_response(user_input)

        print("PyBot:", response)
