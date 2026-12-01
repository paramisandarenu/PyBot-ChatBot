
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

from chatbot import Chatbot
from storage import ConversationStorage, SettingsStorage


# =====================================================
# PYBOT - PREMIUM MIDNIGHT NAVY & ROYAL BLUE
# =====================================================

COLORS = {
    "background": "#080E1C",
    "sidebar": "#0D1729",
    "header": "#101A2D",

    "surface": "#1A2942",
    "surface_hover": "#243956",
    "border": "#2A3D59",

    "primary": "#3978E8",
    "primary_hover": "#2B64CF",
    "primary_light": "#83ADFF",

    "text": "#F0F4FC",
    "secondary": "#C1CDDF",
    "muted": "#899AB3",

    "user_bubble": "#1C3A68",
    "bot_bubble": "#17263C",

    "success": "#39C99A",
    "input": "#101A2D",
}


class PyBotApp:

    def __init__(self, root):

        self.root = root
        self.bot = Chatbot()

        # Storage
        self.conversation_storage = ConversationStorage()
        self.settings_storage = SettingsStorage()

        self.current_conversation_id = None
        self.current_messages = []

        self.settings = self.settings_storage.load_settings()

        self.nav_items = {}

        self.root.title("PyBot | AI Chat Assistant")
        self.root.geometry("1280x800")
        self.root.minsize(1000, 650)
        self.root.configure(bg=COLORS["background"])

        self.setup_styles()
        self.build_layout()

        self.show_welcome_message()
        self.show_chat()

    # =================================================
    # STYLES
    # =================================================

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Vertical.TScrollbar",
            background=COLORS["surface"],
            troughcolor=COLORS["background"],
            bordercolor=COLORS["background"],
            arrowcolor=COLORS["muted"],
            relief="flat"
        )

    # =================================================
    # MAIN LAYOUT
    # =================================================

    def build_layout(self):

        self.main_container = tk.Frame(
            self.root,
            bg=COLORS["background"]
        )
        self.main_container.pack(fill="both", expand=True)

        self.build_sidebar()

        self.content_area = tk.Frame(
            self.main_container,
            bg=COLORS["background"]
        )
        self.content_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.build_header()

        # Workspace holds the different pages
        self.workspace = tk.Frame(
            self.content_area,
            bg=COLORS["background"]
        )
        self.workspace.pack(
            fill="both",
            expand=True
        )

        self.build_chat_page()

        self.history_page = tk.Frame(
            self.workspace,
            bg=COLORS["background"]
        )

        self.settings_page = tk.Frame(
            self.workspace,
            bg=COLORS["background"]
        )

    # =================================================
    # SIDEBAR
    # =================================================

    def build_sidebar(self):

        self.sidebar = tk.Frame(
            self.main_container,
            bg=COLORS["sidebar"],
            width=255,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Brand
        brand = tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"]
        )
        brand.pack(fill="x", padx=22, pady=(28, 38))

        logo = tk.Frame(
            brand,
            bg=COLORS["primary"],
            width=43,
            height=43
        )
        logo.pack(side="left")
        logo.pack_propagate(False)

        tk.Label(
            logo,
            text="P",
            font=("Segoe UI", 22, "bold"),
            bg=COLORS["primary"],
            fg="white"
        ).pack(expand=True)

        brand_text = tk.Frame(
            brand,
            bg=COLORS["sidebar"]
        )
        brand_text.pack(side="left", padx=12)

        tk.Label(
            brand_text,
            text="PyBot",
            font=("Segoe UI", 21, "bold"),
            bg=COLORS["sidebar"],
            fg=COLORS["text"]
        ).pack(anchor="w")

        tk.Label(
            brand_text,
            text="CHAT ASSISTANT",
            font=("Segoe UI", 8, "bold"),
            bg=COLORS["sidebar"],
            fg=COLORS["primary_light"]
        ).pack(anchor="w", pady=(2, 0))

        # New conversation
        self.make_button(
            self.sidebar,
            "+   New Conversation",
            self.clear_chat,
            COLORS["primary"],
            "white",
            COLORS["primary_hover"],
            padx=12,
            pady=13
        ).pack(fill="x", padx=18, pady=(0, 34))

        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["sidebar"],
            fg=COLORS["muted"]
        ).pack(anchor="w", padx=24, pady=(0, 12))

        self.sidebar_item(
            "◈",
            "Chat Assistant",
            self.show_chat
        )

        self.sidebar_item(
            "◷",
            "Conversation History",
            self.show_history
        )

        self.sidebar_item(
            "⚙",
            "Settings",
            self.show_settings
        )

        # About section
        about = tk.Frame(
            self.sidebar,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        about.pack(
            side="bottom",
            fill="x",
            padx=16,
            pady=22
        )

        tk.Label(
            about,
            text="ABOUT PYBOT",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["primary_light"]
        ).pack(anchor="w", padx=14, pady=(14, 8))

        tk.Label(
            about,
            text="A simple offline chatbot designed to make everyday conversations easier.",
            font=("Segoe UI", 9),
            bg=COLORS["surface"],
            fg=COLORS["secondary"],
            wraplength=190,
            justify="left"
        ).pack(anchor="w", padx=14, pady=(0, 14))

        tk.Label(
            self.sidebar,
            text="PYBOT  •  VERSION 1.0",
            font=("Segoe UI", 8),
            bg=COLORS["sidebar"],
            fg=COLORS["muted"]
        ).pack(side="bottom", pady=(0, 5))

    def sidebar_item(self, icon, title, command):

        item = tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"],
            cursor="hand2"
        )
        item.pack(fill="x", padx=14, pady=3)

        icon_label = tk.Label(
            item,
            text=icon,
            font=("Segoe UI", 14),
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            width=3,
            cursor="hand2"
        )
        icon_label.pack(side="left", padx=(8, 0), pady=12)

        title_label = tk.Label(
            item,
            text=title,
            font=("Segoe UI", 10),
            bg=COLORS["sidebar"],
            fg=COLORS["secondary"],
            cursor="hand2"
        )
        title_label.pack(side="left", pady=12)

        self.nav_items[title] = (
            item,
            icon_label,
            title_label
        )

        for widget in (item, icon_label, title_label):
            widget.bind(
                "<Button-1>",
                lambda event, action=command: action()
            )

    def update_sidebar_selection(self, selected):

        for title, widgets in self.nav_items.items():

            item, icon_label, title_label = widgets

            active = title == selected

            bg = (
                COLORS["surface"]
                if active
                else COLORS["sidebar"]
            )

            item.configure(bg=bg)

            icon_label.configure(
                bg=bg,
                fg=(
                    COLORS["primary_light"]
                    if active
                    else COLORS["muted"]
                )
            )

            title_label.configure(
                bg=bg,
                fg=(
                    COLORS["primary_light"]
                    if active
                    else COLORS["secondary"]
                ),
                font=(
                    ("Segoe UI", 10, "bold")
                    if active
                    else ("Segoe UI", 10)
                )
            )

    # =================================================
    # HEADER
    # =================================================

    def build_header(self):

        header = tk.Frame(
            self.content_area,
            bg=COLORS["header"],
            height=85,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        title_area = tk.Frame(
            header,
            bg=COLORS["header"]
        )
        title_area.pack(side="left", padx=30, pady=17)

        self.header_title = tk.Label(
            title_area,
            text="Chat Assistant",
            font=("Segoe UI", 18, "bold"),
            bg=COLORS["header"],
            fg=COLORS["text"]
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = tk.Label(
            title_area,
            text="Start a conversation with PyBot",
            font=("Segoe UI", 9),
            bg=COLORS["header"],
            fg=COLORS["muted"]
        )
        self.header_subtitle.pack(anchor="w", pady=(2, 0))

        status = tk.Frame(
            header,
            bg=COLORS["header"]
        )
        status.pack(side="right", padx=30)

        tk.Label(
            status,
            text="●",
            font=("Segoe UI", 11),
            bg=COLORS["header"],
            fg=COLORS["success"]
        ).pack(side="left", padx=(0, 7))

        tk.Label(
            status,
            text="ONLINE",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["header"],
            fg=COLORS["success"]
        ).pack(side="left")

    def update_header(self, title, subtitle):

        self.header_title.config(text=title)
        self.header_subtitle.config(text=subtitle)

    # =================================================
    # PAGE NAVIGATION
    # =================================================

    def hide_pages(self):

        for page in (
            self.chat_page,
            self.history_page,
            self.settings_page
        ):
            page.pack_forget()

    def show_chat(self):

        self.hide_pages()

        self.chat_page.pack(
            fill="both",
            expand=True
        )

        self.update_header(
            "Chat Assistant",
            "Start a conversation with PyBot"
        )

        self.update_sidebar_selection("Chat Assistant")

        self.message_entry.focus_set()

    def show_history(self):

        self.hide_pages()

        self.history_page.pack(
            fill="both",
            expand=True
        )

        self.update_header(
            "Conversation History",
            "View and manage your previous conversations"
        )

        self.update_sidebar_selection("Conversation History")

        self.build_history_page()

    def show_settings(self):

        self.hide_pages()

        self.settings_page.pack(
            fill="both",
            expand=True
        )

        self.update_header(
            "Settings",
            "Customize your PyBot experience"
        )

        self.update_sidebar_selection("Settings")

        self.build_settings_page()

    # =================================================
    # CHAT PAGE
    # =================================================

    def build_chat_page(self):

        self.chat_page = tk.Frame(
            self.workspace,
            bg=COLORS["background"]
        )

        self.build_chat_area()
        self.build_input_area()

    # =================================================
    # CHAT AREA
    # =================================================

    def build_chat_area(self):

        chat_container = tk.Frame(
            self.chat_page,
            bg=COLORS["background"]
        )
        chat_container.pack(
            fill="both",
            expand=True,
            padx=28,
            pady=(20, 8)
        )

        self.canvas = tk.Canvas(
            chat_container,
            bg=COLORS["background"],
            highlightthickness=0,
            bd=0
        )
        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = ttk.Scrollbar(
            chat_container,
            orient="vertical",
            command=self.canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.chat_frame = tk.Frame(
            self.canvas,
            bg=COLORS["background"]
        )

        self.chat_window = self.canvas.create_window(
            (0, 0),
            window=self.chat_frame,
            anchor="nw"
        )

        self.chat_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_chat_frame
        )

        self.canvas.bind_all(
            "<MouseWheel>",
            self.scroll_chat
        )

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_chat_frame(self, event):

        self.canvas.itemconfigure(
            self.chat_window,
            width=event.width
        )

    def scroll_chat(self, event):

        if self.canvas.winfo_exists():
            self.canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

    # =================================================
    # INPUT AREA
    # =================================================

    def build_input_area(self):

        bottom = tk.Frame(
            self.chat_page,
            bg=COLORS["background"]
        )
        bottom.pack(fill="x", padx=28, pady=(5, 22))

        input_card = tk.Frame(
            bottom,
            bg=COLORS["input"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        input_card.pack(fill="x")

        self.message_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 12),
            bg=COLORS["input"],
            fg=COLORS["text"],
            insertbackground=COLORS["primary_light"],
            relief="flat",
            bd=0
        )

        self.message_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(18, 10),
            pady=19
        )

        self.placeholder = "Message PyBot..."

        self.message_entry.insert(
            0,
            self.placeholder
        )
        self.message_entry.config(
            fg=COLORS["muted"]
        )

        self.message_entry.bind(
            "<FocusIn>",
            self.clear_placeholder
        )

        self.message_entry.bind(
            "<FocusOut>",
            self.restore_placeholder
        )

        self.update_enter_binding()

               # Clear current conversation button
        self.make_button(
            input_card,
            "Clear Chat",
            self.clear_current_conversation,
            COLORS["surface_hover"],
            COLORS["secondary"],
            COLORS["border"],
            padx=16,
            pady=12
        ).pack(side="right", padx=(4, 9), pady=8)

        # Send button
        self.make_button(
            input_card,
            "Send  ➤",
            self.send_message,
            COLORS["primary"],
            "white",
            COLORS["primary_hover"],
            padx=23,
            pady=12
        ).pack(side="right", padx=4, pady=8)

        tk.Label(
            bottom,
            text="PyBot uses predefined conversation rules to generate responses.",
            font=("Segoe UI", 8),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(pady=(10, 0))

    def update_enter_binding(self):

        if self.settings.get("enter_to_send", True):

            self.message_entry.bind(
                "<Return>",
                self.send_message
            )

        else:

            self.message_entry.unbind("<Return>")

    def clear_placeholder(self, event=None):

        if self.message_entry.get() == self.placeholder:

            self.message_entry.delete(0, "end")
            self.message_entry.config(
                fg=COLORS["text"]
            )

    def restore_placeholder(self, event=None):

        if not self.message_entry.get().strip():

            self.message_entry.delete(0, "end")
            self.message_entry.insert(
                0,
                self.placeholder
            )
            self.message_entry.config(
                fg=COLORS["muted"]
            )

    # =================================================
    # BUTTON DESIGN
    # =================================================

    def make_button(
        self,
        parent,
        text,
        command,
        bg,
        fg,
        hover,
        padx=12,
        pady=8
    ):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10, "bold"),
            bg=bg,
            fg=fg,
            activebackground=hover,
            activeforeground=fg,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=padx,
            pady=pady
        )

        button.bind(
            "<Enter>",
            lambda event: button.config(bg=hover)
        )

        button.bind(
            "<Leave>",
            lambda event: button.config(bg=bg)
        )

        return button

    # =================================================
    # WELCOME SCREEN
    # =================================================

    def show_welcome_message(self):

        welcome = tk.Frame(
            self.chat_frame,
            bg=COLORS["background"]
        )
        welcome.pack(fill="x", pady=(75, 20))

        icon_frame = tk.Frame(
            welcome,
            bg=COLORS["surface"],
            width=75,
            height=75
        )
        icon_frame.pack()
        icon_frame.pack_propagate(False)

        tk.Label(
            icon_frame,
            text="✦",
            font=("Segoe UI", 34),
            bg=COLORS["surface"],
            fg=COLORS["primary_light"]
        ).pack(expand=True)

        tk.Label(
            welcome,
            text="Welcome to PyBot",
            font=("Segoe UI", 26, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(pady=(20, 8))

        tk.Label(
            welcome,
            text="Your conversations start here.",
            font=("Segoe UI", 12),
            bg=COLORS["background"],
            fg=COLORS["secondary"]
        ).pack(pady=(0, 7))

        tk.Label(
            welcome,
            text="Ask a question, explore a topic, or simply say hello.",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(pady=(0, 30))

        tk.Label(
            welcome,
            text="SUGGESTED PROMPTS",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary_light"]
        ).pack(pady=(0, 14))

        suggestions = [
            "Hello, how are you?",
            "What can you do?",
            "What is Python?",
            "Tell me about yourself"
        ]

        suggestion_frame = tk.Frame(
            welcome,
            bg=COLORS["background"]
        )
        suggestion_frame.pack()

        for prompt in suggestions:

            self.make_button(
                suggestion_frame,
                prompt,
                lambda p=prompt: self.send_suggestion(p),
                COLORS["surface"],
                COLORS["secondary"],
                COLORS["surface_hover"],
                padx=18,
                pady=11
            ).pack(pady=5)

    # =================================================
    # CHAT MESSAGES
    # =================================================

    def add_message(
        self,
        sender,
        message,
        is_user=False,
        timestamp=None
    ):

        message_row = tk.Frame(
            self.chat_frame,
            bg=COLORS["background"]
        )
        message_row.pack(
            fill="x",
            padx=15,
            pady=11
        )

        alignment = "e" if is_user else "w"

        bubble_color = (
            COLORS["user_bubble"]
            if is_user
            else COLORS["bot_bubble"]
        )

        message_card = tk.Frame(
            message_row,
            bg=bubble_color,
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        message_card.pack(
            anchor=alignment,
            padx=5
        )

        sender_color = (
            COLORS["primary_light"]
            if is_user
            else COLORS["success"]
        )

        tk.Label(
            message_card,
            text=sender,
            font=("Segoe UI", 9, "bold"),
            bg=bubble_color,
            fg=sender_color
        ).pack(
            anchor="w",
            padx=16,
            pady=(11, 4)
        )

        tk.Label(
            message_card,
            text=message,
            font=("Segoe UI", 11),
            bg=bubble_color,
            fg=COLORS["text"],
            justify="left",
            wraplength=570
        ).pack(
            anchor="w",
            padx=16,
            pady=(0, 7)
        )

        if self.settings.get("show_timestamps", True):

            display_time = timestamp

            if not display_time:
                display_time = datetime.now().strftime("%I:%M %p")

            tk.Label(
                message_card,
                text=display_time,
                font=("Segoe UI", 8),
                bg=bubble_color,
                fg=COLORS["muted"]
            ).pack(
                anchor="e",
                padx=16,
                pady=(0, 10)
            )

        self.root.after(
            80,
            lambda: self.canvas.yview_moveto(1.0)
        )

    # =================================================
    # SEND MESSAGE AND SAVE
    # =================================================

    def send_message(self, event=None):

        user_message = self.message_entry.get().strip()

        if not user_message:
            return "break"

        if user_message == self.placeholder:
            return "break"

        self.message_entry.delete(0, "end")
        self.message_entry.config(
            fg=COLORS["text"]
        )

        user_timestamp = datetime.now()

        self.add_message(
            "You",
            user_message,
            is_user=True,
            timestamp=user_timestamp.strftime("%I:%M %p")
        )

        # Store the user's message
        self.current_messages.append({
            "role": "user",
            "content": user_message,
            "timestamp": user_timestamp.isoformat(timespec="seconds")
        })

        self.current_conversation_id = (
            self.conversation_storage.save_conversation(
                self.current_messages,
                self.current_conversation_id
            )
        )

        # Generate bot response
        bot_response = self.bot.get_response(user_message)

        # Keep the current conversation separate if the user
        # starts another conversation before this response appears.
        conversation_id = self.current_conversation_id
        conversation_messages = self.current_messages

        self.root.after(
            350,
            lambda: self.finish_bot_response(
                bot_response,
                conversation_id,
                conversation_messages
            )
        )

        self.message_entry.focus_set()

        return "break"

    def finish_bot_response(
        self,
        response,
        conversation_id,
        conversation_messages
    ):

        bot_timestamp = datetime.now()

        conversation_messages.append({
            "role": "bot",
            "content": response,
            "timestamp": bot_timestamp.isoformat(timespec="seconds")
        })

        self.conversation_storage.save_conversation(
            conversation_messages,
            conversation_id
        )

        # Display the response only if this conversation
        # is still the currently open conversation.
        if self.current_conversation_id == conversation_id:

            self.add_message(
                "PyBot",
                response,
                is_user=False,
                timestamp=bot_timestamp.strftime("%I:%M %p")
            )

    def send_suggestion(self, prompt):

        self.message_entry.delete(0, "end")
        self.message_entry.insert(0, prompt)
        self.message_entry.config(
            fg=COLORS["text"]
        )

        self.send_message()

    # =================================================
    # CLEAR CURRENT CONVERSATION
    # =================================================

    def clear_current_conversation(self):

        if not self.current_messages:
            messagebox.showinfo(
                "Clear Chat",
                "There are no messages to clear."
            )
            return

        confirm = messagebox.askyesno(
            "Clear Current Conversation",
            "Are you sure you want to clear this conversation?\n\n"
            "Your saved conversation will remain in History."
        )

        if not confirm:
            return

        # Keep the old conversation saved in History.
        # Start a fresh conversation.
        self.current_conversation_id = None
        self.current_messages = []

        # Remove displayed messages
        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        # Display the welcome screen
        self.show_welcome_message()

        # Reset message input
        self.message_entry.delete(0, "end")
        self.restore_placeholder()

        # Stay on the Chat Assistant page
        self.show_chat()

    # =================================================
    # NEW CONVERSATION
    # =================================================

    def clear_chat(self):

        # Start a new conversation without deleting old ones
        self.current_conversation_id = None
        self.current_messages = []

        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        self.show_welcome_message()

        self.message_entry.delete(0, "end")
        self.restore_placeholder()

        self.show_chat()

    # =================================================
    # CONVERSATION SEARCH
    # =================================================

    def clear_history_search_placeholder(self, event=None):

        if self.history_search_entry.get() == "Search conversations...":

            self.history_search_entry.delete(0, "end")
            self.history_search_entry.config(
                fg=COLORS["text"]
            )

    def restore_history_search_placeholder(self, event=None):

        if not self.history_search_entry.get().strip():

            self.history_search_entry.delete(0, "end")
            self.history_search_entry.insert(
                0,
                "Search conversations..."
            )
            self.history_search_entry.config(
                fg=COLORS["muted"]
            )

            self.search_conversations()

    def search_conversations(self, event=None):

        query = self.history_search_entry.get().strip().lower()

        if query == "search conversations...":
            query = ""

        # Search conversation titles and message contents
        filtered_conversations = []

        for conversation in self.all_conversations:

            title = conversation.get("title", "").lower()

            messages = conversation.get("messages", [])

            message_text = " ".join(
                message.get("content", "")
                for message in messages
            ).lower()

            if query in title or query in message_text:
                filtered_conversations.append(conversation)

        self.display_history_conversations(
            filtered_conversations
        )

    # =================================================
    # CONVERSATION HISTORY
    # =================================================

    def build_history_page(self):

        for widget in self.history_page.winfo_children():
            widget.destroy()

        container = tk.Frame(
            self.history_page,
            bg=COLORS["background"]
        )
        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        heading = tk.Frame(
            container,
            bg=COLORS["background"]
        )
        heading.pack(fill="x", pady=(0, 22))

        tk.Label(
            heading,
            text="Your Conversations",
            font=("Segoe UI", 20, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Select a conversation to continue where you left off.",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(5, 0))

         # Delete all conversations button
        self.make_button(
            heading,
            "🗑 Delete All",
            self.delete_all_conversations,
            COLORS["surface"],
            "#FF8585",
            COLORS["surface_hover"],
            padx=14,
            pady=9
        ).pack(side="right", padx=5)

        self.history_list_parent = container

        # Search conversations
        search_container = tk.Frame(
            container,
            bg=COLORS["input"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        search_container.pack(fill="x", pady=(0, 18))

        tk.Label(
            search_container,
            text="⌕",
            font=("Segoe UI", 20),
            bg=COLORS["input"],
            fg=COLORS["primary_light"]
        ).pack(side="left", padx=(14, 8))

        self.history_search_var = tk.StringVar()

        self.history_search_entry = tk.Entry(
            search_container,
            textvariable=self.history_search_var,
            font=("Segoe UI", 11),
            bg=COLORS["input"],
            fg=COLORS["text"],
            insertbackground=COLORS["primary_light"],
            relief="flat",
            bd=0
        )
        self.history_search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 14),
            pady=15
        )

        self.history_search_entry.insert(
            0,
            "Search conversations..."
        )
        self.history_search_entry.config(
            fg=COLORS["muted"]
        )

        self.history_search_entry.bind(
            "<FocusIn>",
            self.clear_history_search_placeholder
        )

        self.history_search_entry.bind(
            "<FocusOut>",
            self.restore_history_search_placeholder
        )

        self.history_search_entry.bind(
            "<KeyRelease>",
            self.search_conversations
        )

                # Load all saved conversations
        self.all_conversations = self.conversation_storage.load_conversations()

        
        self.all_conversations.sort(
            key=lambda item: (
                item.get("pinned", False),
                item.get("updated_at", "")
            ),
            reverse=True
        )

        # Display all conversations initially
        self.display_history_conversations(
            self.all_conversations
        )

    # =================================================
    # DISPLAY SEARCH RESULTS
    # =================================================

    def display_history_conversations(self, conversations):

        # Remove previous results
        if hasattr(self, "history_results_frame"):
            self.history_results_frame.destroy()

        self.history_results_frame = tk.Frame(
            self.history_list_parent,
            bg=COLORS["background"]
        )
        self.history_results_frame.pack(
            fill="both",
            expand=True
        )

        # No conversations found
        if not conversations:

            if self.all_conversations:
                title = "No matching conversations"
                description = "Try another search keyword."
            else:
                title = "No conversations yet"
                description = "Your saved conversations will appear here."

            empty_card = tk.Frame(
                self.history_results_frame,
                bg=COLORS["surface"],
                highlightbackground=COLORS["border"],
                highlightthickness=1
            )
            empty_card.pack(fill="x", pady=20)

            tk.Label(
                empty_card,
                text="◷",
                font=("Segoe UI", 30),
                bg=COLORS["surface"],
                fg=COLORS["primary_light"]
            ).pack(pady=(25, 8))

            tk.Label(
                empty_card,
                text=title,
                font=("Segoe UI", 15, "bold"),
                bg=COLORS["surface"],
                fg=COLORS["text"]
            ).pack(pady=(0, 6))

            tk.Label(
                empty_card,
                text=description,
                font=("Segoe UI", 10),
                bg=COLORS["surface"],
                fg=COLORS["muted"]
            ).pack(pady=(0, 25))

            if not self.all_conversations:

                self.make_button(
                    self.history_results_frame,
                    "Start a New Conversation",
                    self.clear_chat,
                    COLORS["primary"],
                    "white",
                    COLORS["primary_hover"],
                    padx=18,
                    pady=11
                ).pack(anchor="w", pady=10)

            return

        # Scrollable results
        list_container = tk.Frame(
            self.history_results_frame,
            bg=COLORS["background"]
        )
        list_container.pack(
            fill="both",
            expand=True
        )

        history_canvas = tk.Canvas(
            list_container,
            bg=COLORS["background"],
            highlightthickness=0
        )
        history_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = ttk.Scrollbar(
            list_container,
            orient="vertical",
            command=history_canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        history_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        cards_frame = tk.Frame(
            history_canvas,
            bg=COLORS["background"]
        )

        window_id = history_canvas.create_window(
            (0, 0),
            window=cards_frame,
            anchor="nw"
        )

        cards_frame.bind(
            "<Configure>",
            lambda event: history_canvas.configure(
                scrollregion=history_canvas.bbox("all")
            )
        )

        history_canvas.bind(
            "<Configure>",
            lambda event: history_canvas.itemconfigure(
                window_id,
                width=event.width
            )
        )

        for conversation in conversations:

            self.create_history_card(
                cards_frame,
                conversation
            )

   
    def create_history_card(self, parent, conversation):

        # Main conversation card
        card = tk.Frame(
            parent,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        card.pack(
            fill="x",
            pady=7,
            padx=3
        )

        # Conversation details
        details = tk.Frame(
            card,
            bg=COLORS["surface"]
        )
        details.pack(
            side="left",
            fill="both",
            expand=True,
            padx=17,
            pady=15
        )

        title = conversation.get(
            "title",
            "New Conversation"
        )

        # Pinned indicator
        if conversation.get("pinned", False):
            title = "📌  " + title

        tk.Label(
            details,
            text=title,
            font=("Segoe UI", 11, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["text"],
            wraplength=500,
            justify="left"
        ).pack(anchor="w")

        # Date information
        updated_at = conversation.get("updated_at", "")

        try:
            date_text = datetime.fromisoformat(
                updated_at
            ).strftime("%d %b %Y  •  %I:%M %p")
        except (ValueError, TypeError):
            date_text = "Date unavailable"

        message_count = len(
            conversation.get("messages", [])
        )

        tk.Label(
            details,
            text=f"💬 {message_count} messages  •  {date_text}",
            font=("Segoe UI", 8),
            bg=COLORS["surface"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(6, 0))

        # Action buttons
        actions = tk.Frame(
            card,
            bg=COLORS["surface"]
        )
        actions.pack(
            side="right",
            padx=14,
            pady=14
        )

        conversation_id = conversation.get("id")

        # Open
        self.make_button(
            actions,
            "↗ Open",
            lambda cid=conversation_id: self.open_conversation(cid),
            COLORS["primary"],
            "white",
            COLORS["primary_hover"],
            padx=12,
            pady=8
        ).pack(side="left", padx=3)

        # Export
        self.make_button(
            actions,
            "⇩ Export",
            lambda conv=conversation: self.export_conversation(conv),
            COLORS["surface_hover"],
            COLORS["primary_light"],
            COLORS["border"],
            padx=10,
            pady=8
        ).pack(side="left", padx=3)

        # Pin / Unpin
        is_pinned = conversation.get("pinned", False)

        pin_text = "📌" if is_pinned else "📍"

        self.make_button(
            actions,
            pin_text,
            lambda cid=conversation_id: self.toggle_pin_conversation(cid),
            COLORS["surface_hover"],
            COLORS["primary_light"],
            COLORS["border"],
            padx=11,
            pady=8
        ).pack(side="left", padx=3)

        # Rename
        self.make_button(
            actions,
            "✎ Rename",
            lambda cid=conversation_id: self.rename_conversation(cid),
            COLORS["surface_hover"],
            COLORS["secondary"],
            COLORS["border"],
            padx=10,
            pady=8
        ).pack(side="left", padx=3)

        # Delete
        self.make_button(
            actions,
            "⌫ Delete",
            lambda cid=conversation_id: self.delete_conversation(cid),
            COLORS["surface_hover"],
            COLORS["secondary"],
            COLORS["border"],
            padx=10,
            pady=8
        ).pack(side="left", padx=3)

    def open_conversation(self, conversation_id):

        conversation = self.conversation_storage.get_conversation(
            conversation_id
        )

        if not conversation:
            messagebox.showerror(
                "Conversation Not Found",
                "This conversation could not be loaded."
            )
            self.show_history()
            return

        self.current_conversation_id = conversation_id

        self.current_messages = [
            message.copy()
            for message in conversation.get("messages", [])
        ]

        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        if not self.current_messages:
            self.show_welcome_message()

        else:

            for message in self.current_messages:

                is_user = message.get("role") == "user"

                timestamp = message.get("timestamp")

                if timestamp:
                    try:
                        timestamp = datetime.fromisoformat(
                            timestamp
                        ).strftime("%I:%M %p")
                    except (ValueError, TypeError):
                        timestamp = None

                self.add_message(
                    "You" if is_user else "PyBot",
                    message.get("content", ""),
                    is_user=is_user,
                    timestamp=timestamp
                )

        self.show_chat()
    # =================================================
    # EXPORT CONVERSATION
    # =================================================

    def export_conversation(self, conversation):

        title = conversation.get(
            "title",
            "PyBot Conversation"
        )

        messages = conversation.get("messages", [])

        if not messages:
            messagebox.showwarning(
                "Export Conversation",
                "This conversation has no messages to export."
            )
            return

        # Create a safe filename
        safe_title = "".join(
            char if char.isalnum() or char in " -_"
            else "_"
            for char in title
        ).strip()

        if not safe_title:
            safe_title = "PyBot Conversation"

        # Ask the user where to save the file
        file_path = filedialog.asksaveasfilename(
            title="Export PyBot Conversation",
            initialfile=f"{safe_title}.txt",
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        # User cancelled the save window
        if not file_path:
            return

        try:

            export_content = []

            export_content.append("PYBOT CONVERSATION")
            export_content.append("=" * 50)
            export_content.append(f"Title: {title}")

            updated_at = conversation.get("updated_at", "")

            try:
                date_text = datetime.fromisoformat(
                    updated_at
                ).strftime("%d %B %Y, %I:%M %p")
            except (ValueError, TypeError):
                date_text = "Unavailable"

            export_content.append(f"Last Updated: {date_text}")
            export_content.append("=" * 50)
            export_content.append("")

            # Add all conversation messages
            for message in messages:

                role = message.get("role", "bot")

                sender = (
                    "You"
                    if role == "user"
                    else "PyBot"
                )

                content = message.get("content", "")

                timestamp = message.get("timestamp", "")

                if timestamp:
                    try:
                        timestamp = datetime.fromisoformat(
                            timestamp
                        ).strftime("%I:%M %p")
                    except (ValueError, TypeError):
                        timestamp = ""

                if timestamp:
                    export_content.append(
                        f"{sender} ({timestamp}):"
                    )
                else:
                    export_content.append(f"{sender}:")

                export_content.append(content)
                export_content.append("")

            export_content.append("=" * 50)
            export_content.append("Exported from PyBot Chat Assistant")

            # Write the text file
            with open(
                file_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write("\n".join(export_content))

            messagebox.showinfo(
                "Export Successful",
                "Your conversation has been exported successfully!"
            )

        except OSError as error:

            messagebox.showerror(
                "Export Failed",
                f"Could not save the conversation.\n\n{error}"
            )

    # =================================================
    # RENAME CONVERSATION
    # =================================================

    def rename_conversation(self, conversation_id):

        # Find the selected conversation
        conversation = next(
            (
                conv for conv in self.all_conversations
                if conv.get("id") == conversation_id
            ),
            None
        )

        if not conversation:
            messagebox.showerror(
                "Rename Conversation",
                "Conversation not found."
            )
            return

        # Ask for a new title
        from tkinter import simpledialog

        new_title = simpledialog.askstring(
            "Rename Conversation",
            "Enter a new conversation title:",
            initialvalue=conversation.get(
                "title",
                "New Conversation"
            ),
            parent=self.root
        )

        if new_title is None:
            return

        new_title = new_title.strip()

        if not new_title:
            messagebox.showwarning(
                "Invalid Title",
                "Conversation title cannot be empty."
            )
            return

        # Update the selected conversation
        conversation["title"] = new_title

        # Save updated conversations
        self.conversation_storage._write_conversations(
            self.all_conversations
        )

        # Refresh conversation history
        self.show_history()

    # =================================================
    # PIN / UNPIN CONVERSATION
    # =================================================

    def toggle_pin_conversation(self, conversation_id):

        # Find the selected conversation
        conversation = next(
            (
                conv for conv in self.all_conversations
                if conv.get("id") == conversation_id
            ),
            None
        )

        if not conversation:
            messagebox.showerror(
                "Pin Conversation",
                "Conversation not found."
            )
            return

        # Toggle pinned status
        conversation["pinned"] = not conversation.get(
            "pinned",
            False
        )

        # Save updated conversations
        self.conversation_storage._write_conversations(
            self.all_conversations
        )

        # Refresh conversation history
        self.show_history()
    
    # =================================================
    # DELETE CONVERSATION
    # =================================================

    def delete_conversation(self, conversation_id):

        confirm = messagebox.askyesno(
            "Delete Conversation",
            "Are you sure you want to permanently delete this conversation?"
        )

        if not confirm:
            return

        self.conversation_storage.delete_conversation(
            conversation_id
        )

        if self.current_conversation_id == conversation_id:

            self.current_conversation_id = None
            self.current_messages = []

            for widget in self.chat_frame.winfo_children():
                widget.destroy()

            self.show_welcome_message()

        messagebox.showinfo(
            "Conversation Deleted",
            "The conversation has been deleted successfully."
        )

        self.show_history()

    def delete_all_conversations(self):

        if not self.all_conversations:
            messagebox.showinfo(
                "No Conversations",
                "There are no saved conversations to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Delete All Conversations",
            "Are you sure you want to delete ALL saved conversations?\n\n"
            "This action cannot be undone."
        )

        if not confirm:
            return

        # Delete all saved conversations
        self.conversation_storage._write_conversations([])

        # Clear the conversation list
        self.all_conversations = []

        # Clear the current conversation
        self.current_conversation_id = None
        self.messages = []

        # Refresh the History page
        self.show_history()

        messagebox.showinfo(
            "History Cleared",
            "All saved conversations have been deleted successfully."
        )

    # =================================================
    # SETTINGS
    # =================================================

    def build_settings_page(self):

        for widget in self.settings_page.winfo_children():
            widget.destroy()

        container = tk.Frame(
            self.settings_page,
            bg=COLORS["background"]
        )
        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        tk.Label(
            container,
            text="Preferences",
            font=("Segoe UI", 20, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Manage how PyBot behaves during your conversations.",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(5, 24))

        # Message settings
        settings_card = tk.Frame(
            container,
            bg=COLORS["surface"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )
        settings_card.pack(fill="x")

        tk.Label(
            settings_card,
            text="CHAT PREFERENCES",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["primary_light"]
        ).pack(anchor="w", padx=20, pady=(18, 12))

        self.timestamp_var = tk.BooleanVar(
            value=self.settings.get("show_timestamps", True)
        )

        self.enter_var = tk.BooleanVar(
            value=self.settings.get("enter_to_send", True)
        )

        self.create_setting_option(
            settings_card,
            "Show message timestamps",
            "Display the time each message was sent.",
            self.timestamp_var
        )

        self.create_setting_option(
            settings_card,
            "Press Enter to send",
            "Send your message by pressing the Enter key.",
            self.enter_var
        )

        # Save settings
        buttons = tk.Frame(
            container,
            bg=COLORS["background"]
        )
        buttons.pack(anchor="w", pady=22)

        self.make_button(
            buttons,
            "Save Settings",
            self.save_settings,
            COLORS["primary"],
            "white",
            COLORS["primary_hover"],
            padx=20,
            pady=11
        ).pack(side="left", padx=(0, 10))

        self.make_button(
            buttons,
            "Reset to Default",
            self.reset_settings,
            COLORS["surface"],
            COLORS["secondary"],
            COLORS["surface_hover"],
            padx=18,
            pady=11
        ).pack(side="left")

        tk.Label(
            container,
            text="Your preferences are stored locally on this computer.",
            font=("Segoe UI", 9),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(5, 0))

    def create_setting_option(
        self,
        parent,
        title,
        description,
        variable
    ):

        option = tk.Frame(
            parent,
            bg=COLORS["surface"]
        )
        option.pack(
            fill="x",
            padx=20,
            pady=12
        )

        text_area = tk.Frame(
            option,
            bg=COLORS["surface"]
        )
        text_area.pack(
            side="left",
            fill="x",
            expand=True
        )

        tk.Label(
            text_area,
            text=title,
            font=("Segoe UI", 11, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["text"]
        ).pack(anchor="w")

        tk.Label(
            text_area,
            text=description,
            font=("Segoe UI", 9),
            bg=COLORS["surface"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(4, 0))

        checkbox = tk.Checkbutton(
            option,
            variable=variable,
            bg=COLORS["surface"],
            fg=COLORS["primary_light"],
            activebackground=COLORS["surface"],
            activeforeground=COLORS["primary_light"],
            selectcolor=COLORS["header"],
            relief="flat",
            bd=0,
            cursor="hand2"
        )
        checkbox.pack(side="right", padx=12)

        tk.Frame(
            parent,
            bg=COLORS["border"],
            height=1
        ).pack(fill="x", padx=20, pady=(5, 0))

    def save_settings(self):

        self.settings = {
            "show_timestamps": self.timestamp_var.get(),
            "enter_to_send": self.enter_var.get()
        }

        self.settings_storage.save_settings(
            self.settings
        )

        self.update_enter_binding()

        # Refresh the current chat to apply timestamp preference
        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        if self.current_messages:

            for message in self.current_messages:

                is_user = message.get("role") == "user"

                timestamp = message.get("timestamp")

                if timestamp:
                    try:
                        timestamp = datetime.fromisoformat(
                            timestamp
                        ).strftime("%I:%M %p")
                    except (ValueError, TypeError):
                        timestamp = None

                self.add_message(
                    "You" if is_user else "PyBot",
                    message.get("content", ""),
                    is_user=is_user,
                    timestamp=timestamp
                )

        else:
            self.show_welcome_message()

        messagebox.showinfo(
            "Settings Saved",
            "Your preferences have been saved successfully."
        )

    def reset_settings(self):

        confirm = messagebox.askyesno(
            "Reset Settings",
            "Restore all settings to their default values?"
        )

        if not confirm:
            return

        self.settings = self.settings_storage.reset_settings()

        self.build_settings_page()

        self.update_enter_binding()

        # Refresh messages using default timestamp preference
        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        if self.current_messages:

            for message in self.current_messages:

                is_user = message.get("role") == "user"

                timestamp = message.get("timestamp")

                if timestamp:
                    try:
                        timestamp = datetime.fromisoformat(
                            timestamp
                        ).strftime("%I:%M %p")
                    except (ValueError, TypeError):
                        timestamp = None

                self.add_message(
                    "You" if is_user else "PyBot",
                    message.get("content", ""),
                    is_user=is_user,
                    timestamp=timestamp
                )

        else:
            self.show_welcome_message()

        messagebox.showinfo(
            "Settings Reset",
            "PyBot settings have been restored to their defaults."
        )


# =====================================================
# RUN APPLICATION
# =====================================================

def main():

    root = tk.Tk()
    app = PyBotApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
