from  smalltalk import find_small_talk
import re
from flask import Flask, render_template, request
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

history = []
misscount = 0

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

@app.route("/", methods=["GET", "POST"])
def home():
    global misscount
    cb = ""

    if request.method == "GET":
        history.clear()
        misscount = 0

    if request.method == "POST":
        raw_question = request.form.get("questionvar", "").strip()
        small_talk_reply, _ = find_small_talk(raw_question)

        if small_talk_reply:
            cb = small_talk_reply
            misscount = 0
        else:
            cleaned = re.sub(r"[^\w\s+]", "", raw_question.lower())
            cleaned = re.sub(r"(.)\1{2,}", r"\1\1", cleaned)
            cb = chatbot_qa.get(cleaned, "Sorry, I don't understand that yet.")

            if cb == "Sorry, I don't understand that yet.":
                misscount += 1
                if misscount >= 3:
                    cb = "Sorry, our team will contact you soon."
            else:
                misscount = 0

        history.append({"question": raw_question, "answer": cb})
        print(f"Miss count: {misscount}")

    return render_template("index.html", htmlresult=cb, htmlhistory=history, htmlmiss=misscount)


@app.route("/email", methods=["GET", "POST"])
def email():
    global misscount

    if request.method == "POST":
        user_email = request.form.get("emailvar")

        msg = EmailMessage()
        msg["Subject"] = "Support Follow-Up"
        msg["From"] = "ashwinbalasubramanian16@gmail.com"
        msg["To"] = user_email
        msg.set_content("Hi! Our team received your message and will contact you soon.")

        # Replace the second string below with your 16-character Google App Password
        with smtplib.SMTP_SSL("smtp." + "gmail.com", 465) as smtp:
            smtp.login("ashwinbalasubramanian16@gmail.com", "ekba iqic bjeo jit")
            smtp.send_message(msg)

        misscount = 0
        return render_template("index.html", htmlresult="Email sent!", htmlhistory=history, htmlmiss=misscount)

    return render_template("index.html", htmlresult="", htmlhistory=history, htmlmiss=misscount)


if __name__ == "__main__":
    app.run(port=5081, )