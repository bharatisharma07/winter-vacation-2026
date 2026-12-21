import random
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder=".", static_url_path="")

fortunes = [
    "Today you will understand recursion. (See: recursion.)",
    "A friendly pigeon will bring you good news.",
    "Your next commit will be your best one yet.",
    "The stars say: drink some water and take a break.",
    "Someone is quietly proud of you.",
    "A bug you fix today will teach you something forever.",
    "Your future self is cheering for you.",
    "A tiny step today is still a step.",
]


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/fortune")
def get_fortune():
    return jsonify({"fortune": random.choice(fortunes)})


if __name__ == "__main__":
    app.run(debug=True)