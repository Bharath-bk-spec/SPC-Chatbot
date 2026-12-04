from flask import Flask, render_template, request, jsonify
import json
import random
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Flask app
app = Flask(__name__)

# Load intents
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)["intents"]

# Prepare training data
patterns = []
tags = []

for intent in intents:
    for pattern in intent["patterns"]:
        patterns.append(pattern.lower())
        tags.append(intent["tag"])

# Train vectorizer
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(patterns)

# Predict intent
def predict_intent(message, threshold=0.2):
    message = message.lower()

    user_vector = vectorizer.transform([message])
    similarity = cosine_similarity(user_vector, tfidf_matrix).flatten()

    best_index = np.argmax(similarity)

    if similarity[best_index] < threshold:
        return "fallback"

    return tags[best_index]

# Get chatbot response
def get_response(tag):
    for intent in intents:
        if intent["tag"] == tag:
            return random.choice(intent["responses"])

    return "Sorry, I didn't understand."

# Home route
@app.route("/")
def home():
    return render_template("index.html")

# Chat route
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    message = data.get("message", "").strip()

    if not message:
        return jsonify({
            "response": "Please type something"
        })

    intent = predict_intent(message)
    response = get_response(intent)

    return jsonify({
        "response": response,
        "intent": intent
    })

# Test route
@app.route("/test")
def test():
    return "Server Working"

# Run app
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False,
        threaded=False
    )