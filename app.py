"""Aplikasi web analisis sentimen ulasan marketplace."""
from pathlib import Path

import joblib
from flask import Flask, jsonify, render_template, request

from preprocess import tahapan

MAX_LENGTH = 1000

app = Flask(__name__)
model = joblib.load(Path(__file__).parent / "model_svm.joblib")


def word_influence(words, score):
    """Ukur pengaruh tiap kata: selisih skor jika kata itu dihapus."""
    influence = []
    for index, word in enumerate(words):
        remaining = " ".join(words[:index] + words[index + 1:])
        change = score - model.decision_function([remaining])[0]
        influence.append({"word": word, "value": round(float(change), 3)})
    return influence


def analyze(review):
    """Kembalikan hasil analisis, atau None jika tidak ada kata yang dikenal."""
    steps = tahapan(review)
    cleaned = steps["Stemming"]
    if model[0].transform([cleaned]).nnz == 0:
        return None
    score = float(model.decision_function([cleaned])[0])
    return {
        "label": "positif" if score > 0 else "negatif",
        "score": round(score, 3),
        "steps": list(steps.items()),
        "words": word_influence(cleaned.split(), score),
    }


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/predict")
def predict():
    data = request.get_json(silent=True) or {}
    review = str(data.get("review", "")).strip()
    if not review:
        return jsonify(error="Tulis ulasan terlebih dahulu."), 400
    if len(review) > MAX_LENGTH:
        return jsonify(error=f"Ulasan maksimal {MAX_LENGTH} karakter."), 400
    result = analyze(review)
    if result is None:
        return jsonify(error="Kata dalam ulasan belum dikenal model. Coba kalimat lain."), 422
    return jsonify(result)


if __name__ == "__main__":
    app.run()
