from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)
chatbot = pipeline("conversational", model="microsoft/DialoGPT-small")

@app.route("/", methods=["GET", "POST"])
def index():
    user_input = ""
    bot_reply = ""
    if request.method == "POST":
        user_input = request.form["message"]
        bot_reply = chatbot(user_input)[0]['generated_text']
    return render_template("index.html", user_input=user_input, bot_reply=bot_reply)

if __name__ == "__main__":
    app.run(debug=True)
