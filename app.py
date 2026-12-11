
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Webhook працює!"

@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json()

    intent = req["queryResult"]["intent"]["displayName"]

    if intent == "Deadline":
        return jsonify({
            "fulfillmentText": "Дедлайн: 25 числа цього місяця"
        })

    return jsonify({
        "fulfillmentText": "Я не зрозумів запит"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
