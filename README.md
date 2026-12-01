
# PyBot – Python Desktop Chatbot

PyBot is a Python-based chatbot project featuring two Tkinter interfaces: a simple notebook-version prototype and an enhanced desktop application.

The desktop application provides a premium graphical interface with conversation management, history, settings, and message-handling features.

## Project Versions

### 1. Desktop GUI Version
The enhanced version, built with Python and Tkinter.

### 2. Notebook Version
A simpler chatbot interface developed as an earlier prototype. It also uses Tkinter and supports basic conversations.

## Features

- Interactive chatbot conversations
- Premium midnight navy and royal blue interface
- Conversation history
- Search conversations
- Rename conversations
- Pin and unpin conversations
- Delete individual conversations
- Delete all conversations
- Export conversations as text files
- Copy chatbot messages
- Regenerate chatbot responses
- Delete individual messages
- Customizable settings
- Show or hide timestamps
- Enter-to-send option
- Multiline message input
- JSON-based conversation and settings storage

## Technologies Used

- Python
- Tkinter
- Regular Expressions (re)
- JSON
- Object-Oriented Programming
- Jupyter Notebook

## Project Structure

```text
PyBot-ChatBot/
├── main.py
├── chatbot.py
├── responses.py
├── storage.py
├── notebook_version/
├── data/
├── screenshots/
├── README.md
└── .gitignore
```

## Screenshots

### Main Chat Interface
![Main Chat](screenshots/main-chat.png)

### Conversation History
![Conversation History](screenshots/conversation-history.png)

### Settings
![Settings](screenshots/settings.png)

## Installation and Setup

### Requirements
- Python 3.x
- Tkinter (usually included with Python installations)

### Run the Desktop Application

1. Clone this repository:

```bash
git clone https://github.com/paramisandarenu/PyBot-ChatBot.git
```

2. Open the project folder:

```bash
cd PyBot-ChatBot
```

3. Run the application:

```bash
python main.py
```

### Run the Notebook Version

Open the `notebook_version` folder and run the notebook using Jupyter Notebook or VS Code.

## How It Works

PyBot uses a rule-based chatbot engine. It processes user messages, identifies matching patterns using regular expressions, and selects suitable predefined responses.

Conversation data and application settings are stored locally using JSON files.

## Project Purpose

This project was developed to practise Python programming, GUI development, object-oriented programming, regular expressions, file handling, and application data management.

## Current Limitations

- Responses are based on predefined rules and patterns.
- It does not use machine learning or a generative AI model.
- Its responses are limited to the patterns and responses defined in the project.

## Future Improvements

- SQLite database integration
- More conversation patterns and response categories
- Automated testing
- Optional AI API integration

## Author

**Parami Sandarenu Perera**

Computer Sciences and Technology Undergraduate  
Sabaragamuwa University of Sri Lanka
