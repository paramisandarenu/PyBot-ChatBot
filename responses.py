
import random


# =====================================================
# PYBOT - CHATBOT RESPONSE DATABASE
# =====================================================

RESPONSE_RULES = [

    # -----------------------------------------
    # GREETINGS
    # -----------------------------------------

    {
        "patterns": [
            r"\bhi\b",
            r"\bhello\b",
            r"\bhey\b",
            r"\bgood morning\b",
            r"\bgood afternoon\b",
            r"\bgood evening\b"
        ],
        "responses": [
            "Hello! Welcome back. How can I help you today?",
            "Hi there! It's nice to chat with you.",
            "Hey! What would you like to talk about?",
            "Hello! I'm PyBot. Ready for a conversation?"
        ]
    },

    # -----------------------------------------
    # HOW ARE YOU
    # -----------------------------------------

    {
        "patterns": [
            r"\bhow are you\b",
            r"\bhow are you doing\b",
            r"\bhow is it going\b"
        ],
        "responses": [
            "I'm doing great! Thanks for asking. How are you?",
            "I'm functioning perfectly and ready to chat!",
            "I'm doing well. What can I help you with today?"
        ]
    },

    # -----------------------------------------
    # CHATBOT IDENTITY
    # -----------------------------------------

    {
        "patterns": [
            r"\bwho are you\b",
            r"\bwhat are you\b",
            r"\byour name\b",
            r"\bwhat is your name\b"
        ],
        "responses": [
            "I'm PyBot, your friendly Python-based chatbot.",
            "My name is PyBot. I'm a rule-based chatbot designed to have simple conversations.",
            "I'm PyBot! I can answer questions using predefined conversation rules."
        ]
    },

    # -----------------------------------------
    # CHATBOT CAPABILITIES
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat can you do\b",
            r"\byour capabilities\b",
            r"\bhow can you help\b",
            r"\bwhat are your features\b"
        ],
        "responses": [
            "I can answer predefined questions, discuss programming topics, respond to greetings, and have simple conversations.",
            "I can help with basic questions about Python, technology, education, and general topics.",
            "I'm designed for simple conversations using pattern matching and predefined responses."
        ]
    },

    # -----------------------------------------
    # PYTHON
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is python\b",
            r"\bdefine python\b",
            r"\btell me about python\b"
        ],
        "responses": [
            "Python is a high-level, interpreted programming language known for its simple syntax and readability.",
            "Python is widely used in web development, data science, automation, artificial intelligence, and machine learning.",
            "Python is a popular programming language that helps developers build many different types of applications."
        ]
    },

    # -----------------------------------------
    # PROGRAMMING
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is programming\b",
            r"\bdefine programming\b",
            r"\bprogramming language\b"
        ],
        "responses": [
            "Programming is the process of writing instructions that tell a computer how to perform tasks.",
            "Programming allows us to create software, websites, mobile applications, and many other digital solutions.",
            "A programming language provides a way for humans to communicate instructions to computers."
        ]
    },

    # -----------------------------------------
    # COMPUTER SCIENCE
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is computer science\b",
            r"\bdefine computer science\b",
            r"\bcomputer science\b"
        ],
        "responses": [
            "Computer Science is the study of computers, algorithms, programming, data, and computational systems.",
            "Computer Science combines problem-solving, logical thinking, software development, and information technology.",
            "Computer Science helps us understand how digital systems work and how to develop new technologies."
        ]
    },

    # -----------------------------------------
    # ARTIFICIAL INTELLIGENCE
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is artificial intelligence\b",
            r"\bwhat is ai\b",
            r"\bdefine ai\b",
            r"\bartificial intelligence\b"
        ],
        "responses": [
            "Artificial Intelligence (AI) is a field of computer science that focuses on creating systems capable of performing tasks that normally require human intelligence.",
            "AI is used in areas such as image recognition, language processing, recommendation systems, and robotics.",
            "Artificial Intelligence enables computer systems to perform tasks such as learning, reasoning, and recognising patterns."
        ]
    },

    # -----------------------------------------
    # MACHINE LEARNING
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is machine learning\b",
            r"\bdefine machine learning\b",
            r"\bmachine learning\b"
        ],
        "responses": [
            "Machine Learning is a branch of AI that allows computer systems to learn patterns from data and make predictions.",
            "Machine Learning is used in recommendation systems, fraud detection, image recognition, and forecasting.",
            "In Machine Learning, algorithms learn from examples rather than relying only on manually written rules."
        ]
    },

    # -----------------------------------------
    # DATABASES
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is a database\b",
            r"\bdefine database\b",
            r"\bwhat is sql\b",
            r"\bstructured query language\b"
        ],
        "responses": [
            "A database is an organised collection of information that can be stored, managed, and retrieved.",
            "SQL stands for Structured Query Language. It is used to communicate with relational databases.",
            "Databases help applications store information such as customers, products, transactions, and user accounts."
        ]
    },

    # -----------------------------------------
    # WEB DEVELOPMENT
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat is web development\b",
            r"\bdefine web development\b",
            r"\bhow are websites made\b"
        ],
        "responses": [
            "Web development is the process of creating and maintaining websites and web applications.",
            "HTML structures web pages, CSS controls their appearance, and JavaScript adds interactivity.",
            "Web development includes frontend development, backend development, and database integration."
        ]
    },

    # -----------------------------------------
    # EDUCATION AND LEARNING
    # -----------------------------------------

    {
        "patterns": [
            r"\bhow can i learn programming\b",
            r"\bhow to learn programming\b",
            r"\bhow can i improve my skills\b"
        ],
        "responses": [
            "Start with programming fundamentals, practise regularly, and build small projects to improve your skills.",
            "Try learning one concept at a time. Practising with real examples is a great way to improve.",
            "Consistency is important. Even a little programming practice every day can make a difference."
        ]
    },

    # -----------------------------------------
    # MOTIVATION
    # -----------------------------------------

    {
        "patterns": [
            r"\bi feel tired\b",
            r"\bi am tired\b",
            r"\bi feel stressed\b",
            r"\bi am stressed\b",
            r"\bi feel sad\b",
            r"\bi am sad\b"
        ],
        "responses": [
            "I'm sorry you're having a difficult moment. Taking a short break might help.",
            "Remember to be kind to yourself. You don't have to finish everything at once.",
            "It's okay to slow down sometimes. Take a breath and focus on one small step."
        ]
    },

    # -----------------------------------------
    # THANK YOU
    # -----------------------------------------

    {
        "patterns": [
            r"\bthank you\b",
            r"\bthanks\b",
            r"\bthx\b"
        ],
        "responses": [
            "You're very welcome!",
            "Happy to help!",
            "Anytime! Let me know if you have another question.",
            "It's my pleasure!"
        ]
    },

    # -----------------------------------------
    # APOLOGY
    # -----------------------------------------

    {
        "patterns": [
            r"\bi am sorry\b",
            r"\bi'm sorry\b",
            r"\bsorry\b"
        ],
        "responses": [
            "No worries! It's completely okay.",
            "That's alright. How can I help you?",
            "Don't worry about it!"
        ]
    },

    # -----------------------------------------
    # TIME
    # -----------------------------------------

    {
        "patterns": [
            r"\bwhat time is it\b",
            r"\bcurrent time\b"
        ],
        "responses": [
            "I don't have a live clock feature yet, but you can check the time on your computer."
        ]
    },

    #-----------------------------------------
    #RESPONSE_RULES
    #------------------------------------------
    {
    "patterns": [
        r"\btell me about yourself\b",
        r"\bwho are you\b",
        r"\bintroduce yourself\b",
        r"\bdescribe yourself\b"
    ],
    "responses": [
        "Hello! I'm PyBot, a rule-based chatbot developed using Python. I can respond to different topics through predefined conversation patterns and help make everyday conversations more engaging.",
        "I'm PyBot, your friendly offline chatbot! I use Python, regular expressions, and predefined response rules to understand messages and generate suitable replies."
    ]
},

    # -----------------------------------------
    # GOODBYE
    # -----------------------------------------

    {
        "patterns": [
            r"\bbye\b",
            r"\bgoodbye\b",
            r"\bsee you\b",
            r"\bsee you later\b"
        ],
        "responses": [
            "Goodbye! Have a wonderful day!",
            "See you later! It was nice chatting with you.",
            "Take care! Come back whenever you want to chat."
        ]
    }

]


# =====================================================
# FALLBACK RESPONSES
# =====================================================

FALLBACK_RESPONSES = [

    "That's interesting! Could you tell me a little more?",
    "I'm not sure I understand. Could you rephrase that?",
    "I don't have a predefined response for that yet. Try asking me about Python or technology.",
    "Interesting question! I'm still learning how to handle more topics.",
    "Could you ask that in a different way?",
    "I'm a rule-based chatbot, so I can currently answer questions from my predefined topics."
]


# =====================================================
# RANDOM RESPONSE FUNCTION
# =====================================================

def get_random_response(responses):

    return random.choice(responses)
