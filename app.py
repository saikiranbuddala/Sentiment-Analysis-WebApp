from flask import Flask, render_template, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.3:
        sentiment = "Positive"
        emoji = "😊"
        color = "positive"
    elif polarity < -0.3:
        sentiment = "Negative"
        emoji = "😠"
        color = "negative"
    else:
        sentiment = "Neutral"
        emoji = "😐"
        color = "neutral"

    # Polarity label
    if polarity >= 0.6:
        polarity_label = "Very Positive"
    elif polarity >= 0.3:
        polarity_label = "Positive"
    elif polarity > -0.3:
        polarity_label = "Neutral"
    elif polarity > -0.6:
        polarity_label = "Negative"
    else:
        polarity_label = "Very Negative"

    # Subjectivity label
    if subjectivity >= 0.6:
        subjectivity_label = "Highly Subjective"
    elif subjectivity >= 0.4:
        subjectivity_label = "Moderately Subjective"
    else:
        subjectivity_label = "Objective"

    word_count = len(text.split())
    sentence_count = len(blob.sentences)
    char_count = len(text)

    return {
        "sentiment": sentiment,
        "emoji": emoji,
        "color": color,
        "polarity": round(polarity, 3),
        "subjectivity": round(subjectivity, 3),
        "polarity_label": polarity_label,
        "subjectivity_label": subjectivity_label,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "char_count": char_count
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    text = ""
    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if text:
            result = analyze_sentiment(text)
    return render_template("index.html", result=result, text=text)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400
    result = analyze_sentiment(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
