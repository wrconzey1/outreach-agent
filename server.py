from flask import Flask, jsonify, request, send_from_directory
import json
import os

app = Flask(__name__)
RESULTS_FILE = "leads.json"

def load_leads():
    if not os.path.exists(RESULTS_FILE):
        return []
    with open(RESULTS_FILE, "r") as f:
        return json.load(f)

def save_leads(leads):
    with open(RESULTS_FILE, "w") as f:
        json.dump(leads, f, indent=2)

@app.route("/")
def index():
    return send_from_directory(".", "dashboard.html")

@app.route("/api/leads")
def get_leads():
    return jsonify(load_leads())

@app.route("/api/leads/<int:idx>/approve", methods=["POST"])
def approve(idx):
    leads = load_leads()
    leads[idx]["status"] = "approved"
    save_leads(leads)
    return jsonify({"ok": True})

@app.route("/api/leads/<int:idx>/skip", methods=["POST"])
def skip(idx):
    leads = load_leads()
    leads[idx]["status"] = "skipped"
    save_leads(leads)
    return jsonify({"ok": True})

@app.route("/api/leads/<int:idx>/edit", methods=["POST"])
def edit(idx):
    leads = load_leads()
    data = request.json
    leads[idx]["email_subject"] = data.get("subject", leads[idx]["email_subject"])
    leads[idx]["email_body"] = data.get("body", leads[idx]["email_body"])
    leads[idx]["status"] = "approved"
    save_leads(leads)
    return jsonify({"ok": True})

if __name__ == "__main__":
    print("\n📋 Dashboard running at http://localhost:5000\n")
    app.run(debug=False, port=5000)
