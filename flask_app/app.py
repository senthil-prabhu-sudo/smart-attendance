# flask_app/app.py
from flask import Flask, render_template
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent / "scripts"))
from db_helper import get_attendance_by_date, init_db

app = Flask(__name__)
init_db()

@app.route("/")
def index():
    rows = get_attendance_by_date()
    return render_template("index.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
