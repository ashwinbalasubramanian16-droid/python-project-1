import re


def squeeze(text):

    result = ""
    for ch in text:
        if not result or result[-1] != ch:
            result += ch
    return result


def clean_words(text):

    text = re.sub(r"[^a-z0-9 ]", " ", text.lower())
    return " ".join(text.split())


SMALL_TALK = [
    {
        "name": "bye",
        "phrases": [
            "bye", "goodbye", "good bye", "bye bye", "bbye", "see you", "see ya",
            "see you later", "see you soon", "cya", "take care", "tata", "ta ta",
            "good night", "gn", "talk to you later", "ttyl", "catch you later",
            "have a nice day", "have a good day", "have a great day",
            "i am leaving", "im leaving", "i have to go", "gotta go", "i must go",
            "exit", "quit", "end chat", "close chat",
        ],
        "exact": ["later"],
        "reply": "Goodbye! Have a wonderful day.",
        "ends_chat": True,
    },
    {
        "name": "thanks",
        "phrases": [
            "thanks", "thank you", "thank u", "thanku", "thank", "thx", "tq", "ty",
            "tysm", "thanks a lot", "thanks a ton", "many thanks", "much appreciated",
            "appreciate it", "i appreciate it", "that was helpful", "very helpful",
            "great help", "thanks for your help", "thank you so much",
        ],
        "reply": "You're welcome! Is there anything else I can help you with?",
        "ends_chat": False,
    },
    {
        "name": "how_are_you",
        "phrases": [
            "how are you", "how r u", "how are u", "how do you do", "how is it going",
            "hows it going", "how are things", "how you doing", "how have you been",
            "whats up", "wassup", "wazzup", "hru", "you good", "u good", "are you ok",
            "are you fine", "are you okay",
        ],
        "reply": "I'm doing great, thank you for asking! How can I help you today?",
        "ends_chat": False,
    },
    {
        "name": "user_is_fine",
        "phrases": [
            "i am fine", "im fine", "i am good", "im good", "i am great", "im great",
            "i am doing well", "doing well", "all good", "i am okay", "im okay",
            "fine thanks", "fine thank you", "good thanks", "good thank you",
            "i am fine too", "me too",
        ],
        "reply": "Glad to hear that! How can I help you today?",
        "ends_chat": False,
    },
    {
        "name": "who_made_you",
        "phrases": [
            "who made you", "who created you", "who built you", "who developed you",
            "who designed you", "who programmed you", "who is your creator",
            "who is your developer", "who is your maker",
        ],
        "reply": "I was built with Python and Flask for Crosspoint Technologies.",
        "ends_chat": False,
    },
    {
        "name": "who_are_you",
        "phrases": [
            "who are you", "what are you", "what is your name", "whats your name",
            "your name", "who is this", "who am i talking to", "who am i chatting with",
            "are you a bot", "are you a robot", "are you human", "are you real",
            "are you ai", "are you a person", "introduce yourself",
            "tell me about yourself", "about you",
        ],
        "reply": "I am the Crosspoint Technologies virtual assistant. "
                 "I can help with our services, contact details and careers.",
        "ends_chat": False,
    },
    {
        "name": "what_can_you_do",
        "phrases": [
            "what can you do", "what do you do", "how can you help",
            "how can you help me", "can you help me", "can you help", "help me",
            "i need help", "need help", "what do you know",
            "what can i ask", "what can i ask you",
            "what questions can i ask", "what can you answer",
        ],
        "exact": ["help", "options", "menu"],
        "reply": "I can tell you about our services, how to contact us and how to "
                 "apply for a job. Just type your question.",
        "ends_chat": False,
    },
    {
        "name": "joke",
        "phrases": [
            "joke", "tell me a joke", "tell a joke", "say a joke", "a joke",
            "make me laugh", "another joke", "one more joke", "something funny",
        ],
        "reply": "Why do programmers prefer dark mode? Because light attracts bugs.",
        "ends_chat": False,
    },
    {
        "name": "nice_to_meet",
        "phrases": [
            "nice to meet you", "pleased to meet you", "good to meet you",
            "glad to meet you",
        ],
        "reply": "Nice to meet you too! How can I help you today?",
        "ends_chat": False,
    },
    {
        "name": "are_you_there",
        "phrases": [
            "are you there", "anyone there", "is anyone there", "hello are you there",
            "are you online", "you there",
        ],
        "reply": "Yes, I'm here! How can I help you?",
        "ends_chat": False,
    },
    {
        "name": "greeting",
        "phrases": [
            "hi", "hello", "hey", "hai", "hallo", "hola", "howdy", "yo", "sup",
            "greetings", "namaste", "namaskar", "namaskara", "vanakkam",
            "good morning", "good afternoon", "good evening", "good day", "gm",
            "hey there", "hi there", "hello there", "hi bot", "hey bot",
            "hello bot", "hi team", "hello team",
        ],
        "reply": "Hello! Welcome to Crosspoint Technologies. How can I help you today?",
        "ends_chat": False,
    },
    {
        "name": "sorry",
        "phrases": [
            "sorry", "my bad", "my mistake", "i am sorry", "im sorry", "apologies",
            "excuse me", "oops", "whoops",
        ],
        "reply": "No problem at all! How can I help you?",
        "ends_chat": False,
    },
    {
        "name": "compliment",
        "phrases": [
            "good job", "well done", "nice work", "great job", "nice bot",
            "good bot", "you are great", "you are good", "you are smart",
            "you are awesome", "awesome bot", "love it", "i like it", "i like you",
        ],
        "exact": ["super", "wow"],
        "reply": "Thank you! I'm happy to help.",
        "ends_chat": False,
    },
    {
        "name": "complaint",
        "phrases": [
            "stupid", "useless", "bad bot", "you are bad", "you are wrong",
            "not helpful", "this is not working", "you dont understand",
            "you do not understand",
        ],
        "reply": "I'm sorry I could not help better. You can reach our team through "
                 "the Contact Us page on our website.",
        "ends_chat": False,
    },
    {
        "name": "laugh",
        "phrases": ["haha", "hehe", "hihi", "lol", "lmao", "rofl"],
        "exact": ["funny"],
        "reply": "Glad you liked it! Is there anything else I can help you with?",
        "ends_chat": False,
    },
    {
        "name": "wait",
        "phrases": [
            "hold on", "one minute", "one sec", "just a minute",
            "just a sec", "give me a minute", "give me a moment", "let me think",
        ],
        "exact": ["wait", "wait please", "hmm"],
        "reply": "Sure, take your time. I'm here when you're ready.",
        "ends_chat": False,
    },
    {
        "name": "confused",
        "phrases": [
            "i dont understand", "i do not understand", "what do you mean",
            "what does that mean", "not clear", "confused",
        ],
        "exact": ["what", "huh", "pardon"],
        "reply": "Sorry for the confusion! You can ask me about our services, "
                 "how to contact us or careers.",
        "ends_chat": False,
    },
    {
        "name": "repeat",
        "phrases": ["say again", "say that again", "once more"],
        "exact": ["repeat", "again"],
        "reply": "Sure! Please type your question again and I will try to help.",
        "ends_chat": False,
    },
    {
        "name": "yes",
        "phrases": [],
        "exact": ["yes", "yeah", "yep", "yup", "ya", "yea", "yes please", "of course"],
        "reply": "Great! Please tell me what you would like to know.",
        "ends_chat": False,
    },
    {
        "name": "no",
        "phrases": [],
        "exact": ["no", "nope", "nah", "no thanks", "no thank you", "not now", "nothing"],
        "reply": "No problem! Let me know if you need anything else.",
        "ends_chat": False,
    },
    {
        "name": "ok",
        "phrases": [],
        "exact": [
            "ok", "okay", "k", "kk", "fine", "cool", "great", "got it", "alright",
            "all right", "sure", "nice", "good", "perfect", "awesome", "understood",
            "i see", "noted", "right", "okie", "okey",
            "ok cool", "ok fine", "ok great", "ok got it", "ok sure",
            "okay cool", "okay fine", "okay great", "okay got it", "okay sure",
        ],
        "reply": "Great! Let me know if you need anything else.",
        "ends_chat": False,
    },
]

# Messages longer than this are probably real questions, not small talk.
MAX_WORDS = 6

# Squeeze every phrase once, so matching is fast and ignores repeated letters.
_PREPARED = [
    (
        item["reply"],
        item["ends_chat"],
        [" " + squeeze(p) + " " for p in item["phrases"]],
        [squeeze(p) for p in item.get("exact", [])],
    )
    for item in SMALL_TALK
]


def find_small_talk(text):
    """Return (reply, ends_chat) for small talk, or (None, False) if no match."""
    squeezed = squeeze(clean_words(text))
    if not squeezed or len(squeezed.split()) > MAX_WORDS:
        return None, False

    padded = " " + squeezed + " "
    for reply, ends_chat, phrases, exact in _PREPARED:
        if squeezed in exact:          # the WHOLE message is a risky short word
            return reply, ends_chat
        for phrase in phrases:         # the message CONTAINS a safe phrase
            if phrase in padded:
                return reply, ends_chat
    return None, False