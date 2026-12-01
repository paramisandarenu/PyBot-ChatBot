
import unittest
import tempfile
import os

from unittest.mock import patch

from storage import ConversationStorage, SettingsStorage


class TestConversationStorage(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.conversations_file = os.path.join(
            self.temp_dir.name,
            "conversations.json"
        )

        self.settings_file = os.path.join(
            self.temp_dir.name,
            "settings.json"
        )

        self.conversation_patch = patch(
            "storage.CONVERSATIONS_FILE",
            self.conversations_file
        )

        self.settings_patch = patch(
            "storage.SETTINGS_FILE",
            self.settings_file
        )

        self.conversation_patch.start()
        self.settings_patch.start()

        self.storage = ConversationStorage()
        self.settings = SettingsStorage()

    def tearDown(self):

        self.conversation_patch.stop()
        self.settings_patch.stop()

        self.temp_dir.cleanup()

    def test_load_empty_conversations(self):

        self.assertEqual(
            self.storage.load_conversations(),
            []
        )

    def test_save_conversation(self):

        messages = [
            {"role": "user", "content": "Hello"},
            {"role": "bot", "content": "Hello! How are you?"}
        ]

        conversation_id = self.storage.save_conversation(messages)

        self.assertIsNotNone(conversation_id)

        conversation = self.storage.get_conversation(
            conversation_id
        )

        self.assertIsNotNone(conversation)
        self.assertEqual(conversation["title"], "Hello")
        self.assertEqual(len(conversation["messages"]), 2)

    def test_delete_conversation(self):

        messages = [
            {"role": "user", "content": "Hello"}
        ]

        conversation_id = self.storage.save_conversation(messages)

        self.storage.delete_conversation(conversation_id)

        self.assertIsNone(
            self.storage.get_conversation(conversation_id)
        )

    def test_default_settings(self):

        settings = self.settings.load_settings()

        self.assertEqual(
            settings,
            {
                "show_timestamps": True,
                "enter_to_send": True
            }
        )

    def test_save_settings(self):

        new_settings = {
            "show_timestamps": False,
            "enter_to_send": False
        }

        self.settings.save_settings(new_settings)

        saved_settings = self.settings.load_settings()

        self.assertEqual(saved_settings, new_settings)


if __name__ == "__main__":
    unittest.main()
