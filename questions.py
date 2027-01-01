QUESTIONS = [
    # should be answered
    {"question": "What did I write about pricing in November?", "source": "pricing"},
    {"question": "Who are my average customers?", "source": "average customers"},
    {"question": "How will I get this to customers?", "source": "distribution"},

    # should be refused
    {"question": "What is the capital of France?", "source": None},
    {"question": "What is the marketing budget?", "source": None},
    {"question": "What did I write about pricing in December?", "source": None},

    # worded differently from the note
    {"question": "How much will the plugin cost?", "source": "pricing"},
    {"question": "Where do I plan to launch this?", "source": "distribution"},
    {"question": "What is my target number of customers?", "source": "average customers"},
    {"question": "Why can't I trust a normal AI chatbot with my notes?", "source": "overall usage"},
    {"question": "Have I ever taken on a project this big before?", "source": "general information"},

    # small facts
    {"question": "What kind of tool do I want to use to reference my notes?", "source": "overall usage"},
    {"question": "What does using a RAG tool put accountability on?", "source": "overall usage"},
    {"question": "Where did I learn the material in my notes?", "source": "overall usage"},
    {"question": "Which project am I going to sit down and take my time for?", "source": "general information"},

    # sounds related, but should be refused
    {"question": "Who are my main competitors?", "source": None},
    {"question": "What programming language is the plugin written in?", "source": None},
    {"question": "What date will the plugin launch?", "source": None},

    # months
    {"question": "How many customers did I want in November?", "source": "average customers"},
    {"question": "What did I write about AI models in December?", "source": "overall usage"},
]