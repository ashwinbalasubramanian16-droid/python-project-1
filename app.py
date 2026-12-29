from  smalltalk import find_small_talk

import re
from flask import Flask, render_template, request,jsonify
import smtplib
from email.message import EmailMessage

app = Flask(__name__)




chatbot_qa = {
    "what is python": "Python is a popular, easy-to-read programming language used for web development, AI, and more.",
    "do you have feelings": "No, I don't have feelings, but I am always happy to help you.",
    "what is the meaning of life": "42—according to The Hitchhiker's Guide to the Galaxy.",
    "do you sleep": "Never! I am available 24/7 whenever you need to chat.",
    "where are you from": "I live in the digital world inside your computer.",
    "how old are you": "I was just created recently, so I'm pretty young in human years.",
    "2+1": "3",
    "2+2": "4",
    "2+3": "5",
}
def clean(text):

    text = re.sub(r"[^a-z0-9+ ]", " ", text.lower())
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)
    return " ".join(text.split())
def find_answer(text):

    padded = " " + text + " "
    for question, answer in chatbot_qa.items():
        if " " + question + " " in padded:
            return answer

    return None
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()[:300]
    try:
        miss_count = int(data.get("miss_count", 0))
    except (TypeError, ValueError):
        miss_count = 0

    if not message:
        return jsonify({"reply": "Please type a message.", "miss_count": miss_count})

    text = clean(message)
# 1. company topics and exact questions first,
    #    so "hi, what are your services" gets the services answer
    reply = find_answer(text)
    if reply:
        return jsonify({"reply": reply, "miss_count": 0})

    # 2. greetings and polite words
    reply, ends_chat = find_small_talk(message)
    if reply:
        return jsonify({"reply": reply, "miss_count": 0, "ended": ends_chat})
        # 3. the bot did not understand
    miss_count+=1
    if miss_count == 1:
        return jsonify({"reply": "Sorry, I don't understand that yet.", "miss_count": 1})
    else:
        return jsonify({"reply": "Sorry, our team will contact you soon.", "miss_count": 0, "ask_email": True})
@app.route("/email", methods=["GET", "POST"])
def email():
    global misscount

    if request.method == "POST":
        user_email = request.form.get("emailvar")
        questions = request.form.get("questionvar", "").strip()[:1000]
        msg = EmailMessage()
        msg["Subject"] = "Support Follow-Up"
        msg["From"] = "ashwinbalasubramanian16@gmail.com"
        msg["To"] = user_email
        msg.set_content("Hi! Our team received your message and will contact you soon.")
        owner_msg = EmailMessage()
        owner_msg["Subject"] = "New chatbot support request"
        owner_msg["From"] = 'ashwinbalasubramanian16@gmail.com'
        owner_msg["To"] = 'ashwinbalasubramanian16@gmail.com'
        owner_msg["Reply-To"] = user_email
        owner_msg.set_content(
            f"A visitor asked for help on the chatbot.\n\nTheir email: {user_email}\n\nWhat they asked:\n{questions}")

        # Replace the second string below with your 16-character Google App Password
        with smtplib.SMTP_SSL("smtp." + "gmail.com", 465) as smtp:
            smtp.login("ashwinbalasubramanian16@gmail.com", "fhfi xxrl mkub bcbf")
            smtp.send_message(owner_msg)
            smtp.send_message(msg)

        return jsonify({"reply": "Email sent!"})




if __name__ == "__main__":
    app.run(port=5081, )