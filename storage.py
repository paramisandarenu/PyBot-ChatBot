
import json
import os
import uuid

from datetime import datetime


# ==========================================
# STORAGE DIRECTORY
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

CONVERSATIONS_FILE = os.path.join(
    DATA_DIR,
    "conversations.json"
)

SETTINGS_FILE = os.path.join(
    DATA_DIR,
    "settings.json"
)


# Create data folder automatically
os.makedirs(DATA_DIR, exist_ok=True)


# ==========================================
# CONVERSATION STORAGE
# ==========================================

class ConversationStorage:
    """
    Handles saving, loading, and deleting
    PyBot conversations using JSON.
    """

    def load_conversations(self):

        if not os.path.exists(CONVERSATIONS_FILE):
            return []

        try:
            with open(
                CONVERSATIONS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                conversations = json.load(file)

                return conversations if isinstance(
                    conversations, list
                ) else []

        except (json.JSONDecodeError, OSError):
            return []

    def save_conversation(self, messages, conversation_id=None):

        conversations = self.load_conversations()

        now = datetime.now().isoformat(timespec="seconds")

        if not messages:
            return None

        if conversation_id is None:

            conversation_id = str(uuid.uuid4())

        title = next(
            (
                message["content"].strip()
                for message in messages
                if message.get("role") == "user"
                and message.get("content", "").strip()
            ),
            "New Conversation"
        )

        # Keep titles readable and avoid cutting words
        if len(title) > 40:
            shortened_title = title[:40].rsplit(" ", 1)[0]

            title = (
                shortened_title
                if shortened_title
                else title[:40]
            )

        existing_conversation = next(
            (
                conversation
                for conversation in conversations
                if conversation.get("id") == conversation_id
            ),
            None
        )

        conversation_data = {
            "id": conversation_id,
            "title": title,
            "messages": messages,

            "pinned": (
                existing_conversation.get("pinned", False)
                if existing_conversation
                else False
            ),

            "created_at": (
                existing_conversation.get("created_at", now)
                if existing_conversation
                else now
            ),
            "updated_at": now
        }

        if existing_conversation:

            conversations = [
                conversation_data
                if conversation.get("id") == conversation_id
                else conversation
                for conversation in conversations
            ]

        else:

            conversations.append(conversation_data)

        self._write_conversations(conversations)

        return conversation_id

    def get_conversation(self, conversation_id):

        conversations = self.load_conversations()

        for conversation in conversations:

            if conversation.get("id") == conversation_id:
                return conversation

        return None

    def delete_conversation(self, conversation_id):

        conversations = self.load_conversations()

        updated_conversations = [
            conversation
            for conversation in conversations
            if conversation.get("id") != conversation_id
        ]

        self._write_conversations(updated_conversations)

    def _write_conversations(self, conversations):

        with open(
            CONVERSATIONS_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                conversations,
                file,
                indent=4,
                ensure_ascii=False
            )


# ==========================================
# SETTINGS STORAGE
# ==========================================

class SettingsStorage:
    """
    Handles loading and saving PyBot preferences.
    """

    DEFAULT_SETTINGS = {
        "show_timestamps": True,
        "enter_to_send": True
    }

    def load_settings(self):

        if not os.path.exists(SETTINGS_FILE):
            return self.DEFAULT_SETTINGS.copy()

        try:

            with open(
                SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                saved_settings = json.load(file)

                if not isinstance(saved_settings, dict):
                    return self.DEFAULT_SETTINGS.copy()

                settings = self.DEFAULT_SETTINGS.copy()
                settings.update(saved_settings)

                return settings

        except (json.JSONDecodeError, OSError):

            return self.DEFAULT_SETTINGS.copy()

    def save_settings(self, settings):

        with open(
            SETTINGS_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                settings,
                file,
                indent=4
            )

    def reset_settings(self):

        self.save_settings(
            self.DEFAULT_SETTINGS.copy()
        )

        return self.DEFAULT_SETTINGS.copy()
