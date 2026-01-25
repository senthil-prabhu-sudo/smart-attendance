# flask_app/app.py
from flask import Flask, render_template, request, jsonify
from pathlib import Path
import sys
import subprocess
import threading
import os
sys.path.append(str(Path(__file__).resolve().parent.parent / "scripts"))
from db_helper import get_attendance_by_date, init_db, add_student

app = Flask(__name__)
init_db()

@app.route("/")
def index():
    rows = get_attendance_by_date()
    return render_template("index.html", rows=rows)

@app.route("/add_student", methods=["POST"])
def add_student_route():
    data = request.get_json()
    name = data.get("name")
    roll = data.get("roll")
    if not name:
        return jsonify({"error": "Name is required"}), 400
    add_student(name, roll)
    # Run capture script in background
    def run_capture():
        script_path = Path(__file__).resolve().parent.parent / "scripts" / "capture_dataset.py"
        subprocess.run([sys.executable, str(script_path), "--name", name, "--num", "50"])
    threading.Thread(target=run_capture).start()
    return jsonify({"message": f"Added {name}. Starting capture..."})

@app.route("/train_model", methods=["POST"])
def train_model_route():
    def run_train():
        script_path = Path(__file__).resolve().parent.parent / "scripts" / "train_model.py"
        subprocess.run([sys.executable, str(script_path)])
    threading.Thread(target=run_train).start()
    return jsonify({"message": "Training model..."})

@app.route("/mark_attendance", methods=["POST"])
def mark_attendance_route():
    def run_recognize():
        script_path = Path(__file__).resolve().parent.parent / "scripts" / "recognize_and_mark.py"
        subprocess.run([sys.executable, str(script_path)])
    threading.Thread(target=run_recognize).start()
    return jsonify({"message": "Starting attendance marking..."})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
