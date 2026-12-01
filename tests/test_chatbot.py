
import unittest

from chatbot import Chatbot


class TestPyBot(unittest.TestCase):

    def setUp(self):
        """Create a chatbot instance before each test."""
        self.bot = Chatbot()

    def test_greeting(self):
        """Test normal greeting messages."""
        response = self.bot.get_response("hello")
        self.assertIsInstance(response, str)
        self.assertTrue(response)

    def test_uppercase_message(self):
        """Test uppercase message handling."""
        response = self.bot.get_response("HELLO")
        self.assertIsInstance(response, str)
        self.assertTrue(response)

    def test_punctuation_handling(self):
        """Test messages containing punctuation."""
        response = self.bot.get_response("hello!!!")
        self.assertIsInstance(response, str)
        self.assertTrue(response)

    def test_extra_spaces(self):
        """Test messages containing extra spaces."""
        response = self.bot.get_response("   hello   ")
        self.assertIsInstance(response, str)
        self.assertTrue(response)

    def test_empty_message(self):
        """Test empty input."""
        response = self.bot.get_response("")
        self.assertEqual(
            response,
            "Please type something so we can chat!"
        )

    def test_whitespace_message(self):
        """Test input containing only spaces."""
        response = self.bot.get_response("     ")
        self.assertEqual(
            response,
            "Please type something so we can chat!"
        )

    def test_invalid_input(self):
        """Test non-string input."""
        response = self.bot.get_response(123)
        self.assertEqual(
            response,
            "Please enter a valid text message."
        )

    def test_fallback_response(self):
        """Test an unrecognised message."""
        response = self.bot.get_response(
            "xyzrandommessage123"
        )
        self.assertIsInstance(response, str)
        self.assertTrue(response)

    def test_chatbot_name(self):
        """Test chatbot name."""
        self.assertEqual(self.bot.name, "PyBot")


if __name__ == "__main__":
    unittest.main()
