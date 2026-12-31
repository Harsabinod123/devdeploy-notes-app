from flask import Flask, jsonify

app = Flask(__name__)

# Notes stored in application memory
notes = [
    {"id": 1, "note": "Learn Docker"},
    {"id": 2, "note": "Learn Kubernetes"},
    {"id": 3, "note": "Learn Jenkins"}
]

# Home API
@app.route("/", methods=["GET"])
def home():
    return "Welcome to DevDeploy Notes Application!"

# Notes API
@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

# Health API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

