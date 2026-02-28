from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def chatbot_response(message):

    msg = message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! How can I help you?"

    elif "your name" in msg:
        return "I am a simple rule based chatbot."

    elif "help" in msg:
        return "You can ask me about courses, internship or projects."

    elif "internship" in msg:
        return "This internship focuses on AI projects like chatbot and recommendation systems."

    elif "project" in msg:
        return "You are currently building AI based mini projects."

    elif "bye" in msg:
        return "Goodbye! Have a nice day 😊"

    elif "thanks" in msg or "thank you" in msg:
        return "You're welcome!"

    else:
        return "Sorry, I didn't understand. Please try another question."


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_msg = data["message"]

    reply = chatbot_response(user_msg)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
