from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from your Flask server!"

@app.route("/movie")
def get_movie():
    movie = {
        "title": "Inception",
        "year": 2010,
        "rating": 8.8,
        "requested_at": datetime.now().isoformat()
    }
    return jsonify(movie)

if __name__ == "__main__":
    app.run(debug=True)
