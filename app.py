import re
from flask import Flask, render_template, request

app = Flask(__name__)
history = []

chatbot_qa = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! What can I do for you?",
    "how are you": "I'm doing great, thank you for asking! How about you?",
    "what is your name": "I am a Python chatbot designed to answer your questions.",
    "who created you": "I was built using Python programming.",
    "what can you do": "I can answer basic questions, chat with you, and help you find information.",
    "a joke": "Why do programmers prefer dark mode? Because light attracts bugs.",
    "are you a robot": "I am a software program, not a physical robot.",
    "where are you from": "I live in the digital world inside your computer.",
    "how old are you": "I was just created recently, so I'm pretty young in human years.",
    "what is python": "Python is a popular, easy-to-read programming language used for web development, AI, and more.",
    "do you have feelings": "No, I don't have feelings, but I am always happy to help you.",
    "can you help me": "Of course! Ask me anything from my list of topics.",
    "what is the meaning of life": "42—according to The Hitchhiker's Guide to the Galaxy.",
    "do you sleep": "Never! I am available 24/7 whenever you need to chat.",
    "thank you": "Thank you very much🙏",
    "thanks": "Thank you very much🙏",
    "bye": "Goodbye! Have a wonderful day.",
    "2+1": "3",
    "2+2": "4",
    "2+3": "5",
    "exit": "Goodbye! Have a wonderful day.",
    "see you later": "See you later too.",
    "what you can do": "I can answer basic questions, chat with you, and help you find information.",
    "tell a joke": "Why do programmers prefer dark mode? Because light attracts bugs.",
    "you": "That's me! Ask away.",
}

aliases = {
    "hii": "hi",
    "hey": "hello",
    "heyy": "hello",
    "helo": "hello",
    "heloo": "hello",
    "helloo": "hello",
    "byee": "bye",
    "youu": "you",
    "u": "you",
    "what u can do": "what can you do",
    "tell me a joke": "a joke",
}


@app.route("/", methods=["GET", "POST"])
def shorten_stretch():
    cb = ""
    if request.method == "POST":
        raw_question = request.form.get("questionvar", "").strip()
        a = re.sub(r"[^\w\s+]", "", raw_question.lower())
        b = re.sub(r"(.)\1{2,}", r"\1\1", a)
        bb = aliases.get(b, b)
        cb = chatbot_qa.get(bb, "Sorry, I don't understand that yet.")
        history.append({"question": raw_question, "answer": cb})
    return render_template("index.html", htmlresult=cb, htmlhistory=history)

if __name__ == "__main__":
    app.run(port=5081, )