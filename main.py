
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from chatbot import Chatbot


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

        self.root.title("PyBot | AI Chat Assistant")
        self.root.geometry("1280x800")
        self.root.minsize(1000, 650)
        self.root.configure(bg=COLORS["background"])

        self.setup_styles()
        self.build_layout()
        self.show_welcome_message()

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
        self.build_chat_area()
        self.build_input_area()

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

        # Navigation title
        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["sidebar"],
            fg=COLORS["muted"]
        ).pack(anchor="w", padx=24, pady=(0, 12))

        self.sidebar_item("◈", "Chat Assistant", active=True)
        self.sidebar_item("◷", "Conversation History")
        self.sidebar_item("⚙", "Settings")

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

    def sidebar_item(self, icon, title, active=False):

        bg = COLORS["surface"] if active else COLORS["sidebar"]
        fg = COLORS["primary_light"] if active else COLORS["secondary"]

        item = tk.Frame(
            self.sidebar,
            bg=bg,
            cursor="hand2"
        )
        item.pack(fill="x", padx=14, pady=3)

        tk.Label(
            item,
            text=icon,
            font=("Segoe UI", 14),
            bg=bg,
            fg=COLORS["primary_light"] if active else COLORS["muted"],
            width=3
        ).pack(side="left", padx=(8, 0), pady=12)

        tk.Label(
            item,
            text=title,
            font=("Segoe UI", 10, "bold" if active else "normal"),
            bg=bg,
            fg=fg
        ).pack(side="left", pady=12)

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

        tk.Label(
            title_area,
            text="Chat Assistant",
            font=("Segoe UI", 18, "bold"),
            bg=COLORS["header"],
            fg=COLORS["text"]
        ).pack(anchor="w")

        tk.Label(
            title_area,
            text="Start a conversation with PyBot",
            font=("Segoe UI", 9),
            bg=COLORS["header"],
            fg=COLORS["muted"]
        ).pack(anchor="w", pady=(2, 0))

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

    # =================================================
    # CHAT AREA
    # =================================================

    def build_chat_area(self):

        chat_container = tk.Frame(
            self.content_area,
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

        self.canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # =================================================
    # INPUT AREA
    # =================================================

    def build_input_area(self):

        bottom = tk.Frame(
            self.content_area,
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

        self.message_entry.bind(
            "<Return>",
            self.send_message
        )

        self.make_button(
            input_card,
            "Send  ➤",
            self.send_message,
            COLORS["primary"],
            "white",
            COLORS["primary_hover"],
            padx=23,
            pady=12
        ).pack(side="right", padx=9, pady=8)

        tk.Label(
            bottom,
            text="PyBot uses predefined conversation rules to generate responses.",
            font=("Segoe UI", 8),
            bg=COLORS["background"],
            fg=COLORS["muted"]
        ).pack(pady=(10, 0))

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

        # Icon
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

    def add_message(self, sender, message, is_user=False):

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

        tk.Label(
            message_card,
            text=datetime.now().strftime("%I:%M %p"),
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
    # SEND MESSAGE
    # =================================================

    def send_message(self, event=None):

        user_message = self.message_entry.get().strip()

        if not user_message:
            return

        if user_message == self.placeholder:
            return

        self.message_entry.delete(0, "end")
        self.message_entry.config(
            fg=COLORS["text"]
        )

        self.add_message(
            "You",
            user_message,
            is_user=True
        )

        bot_response = self.bot.get_response(
            user_message
        )

        self.root.after(
            350,
            lambda: self.add_message(
                "PyBot",
                bot_response,
                is_user=False
            )
        )

        self.message_entry.focus_set()

    def send_suggestion(self, prompt):

        self.message_entry.delete(0, "end")
        self.message_entry.insert(0, prompt)
        self.message_entry.config(
            fg=COLORS["text"]
        )

        self.send_message()

    # =================================================
    # NEW CONVERSATION
    # =================================================

    def clear_chat(self):

        for widget in self.chat_frame.winfo_children():
            widget.destroy()

        self.show_welcome_message()

        self.message_entry.delete(0, "end")
        self.restore_placeholder()
        self.message_entry.focus_set()


# =====================================================
# RUN APPLICATION
# =====================================================

def main():

    root = tk.Tk()
    app = PyBotApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
