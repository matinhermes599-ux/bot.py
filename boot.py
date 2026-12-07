import os
from flask import Flask, request
import urllib.request, json

TOKEN = os.environ["BOT_TOKEN"]
app = Flask(__name__)

@app.route("/")
def home():
    return "ok"

@app.route("/webhook", methods=["POST"])
def webhook():
    u = request.get_json(force=True)
    msg = u.get("message", {})
    text = msg.get("text", "")
    chat = msg.get("chat", {}).get("id")
    if chat and text:
        data = json.dumps({"chat_id": chat, "text": "گفتی: " + text}).encode()
        urllib.request.urlopen(
            "https://api.telegram.org/bot" + TOKEN + "/sendMessage",
            data=data,
            headers={"Content-Type": "application/json"}
        )
    return "ok"
